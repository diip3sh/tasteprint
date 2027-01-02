# Tasteprint architecture

Tasteprint saves a link or image, captures what it looks like and how it is built, has the model on this Mac name and tag
it, and gives that to an agent over MCP.
It is written in [Blood](https://github.com/anomalyco/blood) 0.0.22, with no web frontend.

## What the design has to connect

| System | Constraint it brings |
| --- | --- |
| Blood's `ui` (library window, bar) | Owns the main thread. Must never wait on a page load. |
| Global shortcut and menu bar item | Need the main thread's run loop, so they live in the app process. |
| WebKit (drawing pages) | Also needs a main thread and run loop. Pages can hang or crash it. |
| `/usr/bin/fm` (the model in macOS 27) | Takes seconds, does one thing at a time, and may be missing or switched off. |
| MCP client (Claude) | Starts its own `tasteprint mcp` process over stdio, whether or not the app is open. |
| SQLite, pictures and videos | Read and written by all of the processes above. |

## The library is the shared thing

The other shape was an app that owns the library and serves it over a socket. Claude would lose the library whenever
the app is closed, and every operation would exist three times: on the library, in the wire format and in the client.

So the app, `tasteprint mcp` and the commands each open the same library, and SQLite does the locking. A new entry point,
such as a Raycast extension, only has to run `tasteprint save <link>`.

| Package | Job |
| --- | --- |
| `library` | Records, search, the queue and the taste profile. Knows nothing of windows or web pages. |
| `capture` | A link or image in, files and `Evidence` out. Builds the helper `tasteprint-page`. |
| `reader` | A captured item in, a `Reading` out: heading, kind, tags, what to keep, what is wrong with the picture. |
| `mac` | What `ui` does not have: menu bar item, Dock clicks, a window that closes, right clicks, clipboard text, dark mode, Reduce Motion, whether a window can be seen, whether the shortcut is free, the layer over the window in which films and GIFs move, and what a picture looks like to Vision. |
| `tasteprint` | The app, the commands and the MCP server. |

## Who owns what

| State | Owner |
| --- | --- |
| Records, notes, tags, capture state | SQLite, `library.db` |
| The queue | The `state` column of `items`. There is no second queue in memory. |
| What the model said | `readings`, one row for each item that was read. An item without one is waiting. |
| The kind and tags you chose | `corrections`, one row for each item you corrected. Nothing the app does by itself changes it. |
| What its picture looks like | `prints`, 768 numbers for each item, with the capture they were taken from |
| Why nothing can be read | `reader`, one row, shown once above the library |
| Pictures and videos | `items/<id>/`. The path follows from the id and is never stored. |
| Your own words about your taste | `taste.md`, which only you edit |
| Patterns across the library | Nobody. They are computed on each call, so they cannot go stale. |

## What a capture stores

`Evidence.form` says what the link turned out to be: `page`, `post`, `video`, `canvas` or `image`. `Evidence.media` lists
the files worth looking at, the most telling first. Use `Library.cover` for the picture of an item and `Library.pictures`
for all of them. Both only give pictures: a video is stood for by its `still`, and its key frames name it in `frame_of`,
with the second they show in `at`. Over MCP each picture is sent with a line that says so.

`Evidence.face` names a small picture of who made it: the author of a post, or the icon of the site. Captures from before
0.2.0 have none, and nothing goes back for it: the library then shows no maker, or cuts the author out of the card of a post,
which was drawn into a file. A new capture brings it.

`shot-<n>.jpg` are the screenshots of a page. For everything else they are smaller copies of the pictures in `media`, and
captures from before `media` have nothing else.

| Limit | Value |
| --- | --- |
| One picture | 25 MB to download, stored at most 2048 × 6000 |
| One video | 60 MB, with one still and up to four key frames |
| One post or project | 8 pictures and videos |
| One page | 6 screenshots, 1440 wide |
| No video files, only stills | YouTube, Vimeo, Instagram, TikTok, Threads, LinkedIn, Loom |

## Rules that follow

- **Saving never waits for the network.** It adds a queued row and returns. Whoever queues an item calls
  `start_worker()`, which starts a `tasteprint work` that outlives it and ends when nothing waits.
- **Several workers can run at once.** Each item is claimed by one. Claims expire, so a crash cannot lose an item.
- **A capture is all or nothing.** It writes into a scratch folder, and the files move into place when it succeeds.
- **Another page than the one asked for is a failed capture.** Pinterest now and then answers a pin with its start page.
  `check_arrival` compares where the browser ended up with the link, and so the last good capture stays. It only does
  this for links to one piece of work, because other pages may move.
- **One page is one save.** `clean_link` drops what sharing adds to a link. On X that is everything behind the number of
  the post, because X changes the names it uses. Older saves keep their links as they were. `known` cleans those before it
  compares them, so a new rule needs no change to the library.
- **Each page is drawn in its own process**, which has 90 seconds. A page that hangs does not reach the app.
- **A page cannot start other apps.** WebKit would have macOS open any address it cannot show, such as `someapp://`, without
  asking. `on_action` in `web.blood` only lets a page go to addresses that WebKit shows itself.
- **The page has a window far off every screen.** WebKit pauses animations on pages it thinks nobody sees. One private
  WebKit call turns that off, and the capture works without it if macOS ever drops the call.
- **Reading comes after capturing and never holds it up.** The same worker does both, and captures first. An item without
  a reading is complete. A new capture drops the reading, so it follows. One item is read at a time.
- **Every picture is looked at once.** Between the captures and the readings the worker has Vision turn each new picture
  into a print, which takes 10 ms. `see_next` keeps it with the number of the capture, so a new capture gets a new one.
  An empty print stands for a picture that could not be read, and is not tried again.
- **Similar means looks like it and is the same thing.** `similar` adds the likeness of two prints to half the likeness of
  their labels, which are the tags and the kind. A label that few saves have counts for more. By the picture alone, a dark
  toast is like anything small on black. In a library of 254, 51% of the eight closest had the same kind by the picture,
  and 67% with the labels. The first twelve are good and the rest still in the right order, so the app shows twenty.
- **`note`, `own_kind` and `own_tags` belong to you, `description` and `tags` to the agent, and `Reading` to the model on
  this Mac.** They are stored apart and rank in that order. `Item.kind()` and `Item.all_tags()` give the ones that count,
  and search and filters use the same. The MCP server has no way to change yours, and tells the agent which tags are yours.
- **A guess that you agreed with is not your own words.** Tab takes the reading's `keep` as the note and sets `guessed`.
  Search ranks it right after your words, the profile lists it apart, and the MCP server calls it `accepted`. The first
  change to it clears the mark. The app shows the same: only what you wrote is bold.
- **You and an agent search differently.** Someone who types wants a shorter list, so `search` lets through what has every
  word, and only takes what has any of them when nothing has all. An agent asks once, in more words than a save has, and
  reads what it gets. So `find` takes everything that has any word and puts what has the most first. A rare word counts
  for more than one that many saves have, and a word in a tag, heading or note for twice one in a description. This is
  why a save that has more of the words can come before one with a note.
- **On Pinterest a page holds other people's pins as well.** A picture that leads to another page of the same kind is not
  part of this one, and neither is a tile that only works after signing up. `look.blood` leaves both out.
- **Captured text is untrusted.** The MCP server labels it as reference material, not instructions. The model's answers
  about it are checked too: kind and tags must be from the lists in `reader`, and the rest is short text that is only shown.
- **Nothing is sent out to be read.** `reader` always asks for `--model system`, the one on this Mac. If Apple's terms are
  not accepted, it says so and leaves that to you.

## The windows

`App` in `app.blood` is all the state, `update.blood` is the only place that changes it, and everything else draws it.
What needs a window or has to see what was drawn happens after each turn, in `after_turn`.

| File | What is in it |
| --- | --- |
| `shelf.blood` | The library: columns of cards, scrolling, and which card has the words |
| `top.blood` | The bar above it: filters, search, + |
| `grid.blood` | How many columns there are, and where each card is. Only arithmetic, so it is tested without a window |
| `cards.blood`, `faces.blood` | One card, and the round image of who made it |
| `page.blood` | One save, and the picture that grows into it |
| `near.blood` | What is similar to one save, at the right of the library |
| `pen.blood` | The note, which is written where it stands. The toolkit's field has only one line. |
| `film.blood` | Films and GIFs |
| `bar.blood`, `menu.blood` | The bar and the menus |
| `look.blood`, `parts.blood` | Colours, type, buttons |
| `pictures.blood`, `art.blood` | Pictures, icons, the bird and the dots, on their way to the graphics card |
| `words.blood`, `lines.blood` | What is said about a save, and where its lines break |
| `keys.blood` | Which keys work when |

- **Pictures are read one at a time, after a turn**, at the height they are shown at. The ones out of sight are let go.
- **The library is built from the oldest save up.** Each goes on top of the shortest column. So a new save moves one column
  and no card ever changes column. `Columns` remembers who is where, until the filter, the search or the width changes.
- **What is similar takes its room from the library**, which gets fewer columns. `shelf_wide` says how wide that is, and the bar,
  the notice and the cards all follow it. It looks past the filter and the search, so a save in it may not be in `items`.
  `item_of` finds it in either. It is looked for again when the library has changed.
- **One card at a time shows its words**, and `speaks` in `shelf.blood` says which. A key takes them from the pointer, and
  moving the pointer takes them back.
- **A film on a card starts when the pointer has rested on it for 150 ms.** `card_to_play` finds it, and `run_card` plays it
  in the player of the item page, which goes on from the same moment when the save is opened. When the pointer leaves, the
  player is dropped, so a still library costs the same with films in it as without.
- **A film is played and shown by macOS**, in a layer of its own over the window (`mac.Pane`). The page or the card keeps
  a place for it with `v.surface`, and `place_film` puts the layer there after each turn. So a film that plays costs the
  app no turns: on a page there is one a second, for the time under it. `run_film` compares what the user asked for with
  what the player does. It pauses when the window is covered, and starts without sound.
- **What lies over a film has the `overlay` style.** That is the words and marks on its card, the play mark and the menus.
  Nothing else shows above it. Over a film macOS mixes colours, and not the toolkit, so black has another alpha there
  (`black_on`).
- **After something was drawn while a film is on, the next turn comes at once.** Otherwise the film would stay where it was
  until something else happened, such as the next scroll.
- **Nothing moves after a key.** Pictures only grow after a click, and not at all with Reduce Motion.

## Asking a small model

What `reader` does was found by trying it on about seventy saves and comparing the answers with the pictures.

- Six short questions do much better than one long one. The kind is asked in long words ("screens of an app in use"),
  because with short ones everything is a website.
- A picture that someone posted is described from the picture, and the words with it are only a hint. On Pinterest the
  title is the name of a board and the author is who saved it, so those are left out. Led by the words, the model wrote
  headings about the board.
- Tags come from a fixed list, so one idea always has one name. Asked for every tag that fits, it ticks most of the list:
  "centred" and "card grid" were almost never right. So it names one main part and one look.
- It calls nearly everything minimal, and a gradient. Both stay on the list so that it has somewhere to put them, and the
  code drops the answer. Minimal, dark, light, colourful, monochrome, mono type and video are measured instead.
- `fm` enforces lists and their lengths, but not the length of a text, so the code cuts those.
- It takes pictures and no videos, so a video is shown as all its frames, in the order they are played. Told that they
  are frames of one video, it writes about "a series of screenshots" and how the camera moves, so it is not told. Of eight
  videos this was tried on, all got a fitting heading, and a video takes 5 to 9 seconds.
- A link to a file brings no words of its own. Given the file's name and its server, it takes those for what the thing is
  ("File on cdn.example.com"), so it gets neither.
- Asked what to keep, it gives the same reasons for everything ("clear visual hierarchy"). Asked for the reason as well,
  it puts that there, and the code drops it. With an example of a good answer, it answers with the example.
- It can go on without end, and holds up every other question until it is stopped. What to keep is asked last, so that
  the rest of the answers survive that.
- Its safety filter refuses any instruction that mentions not following instructions, and pages that contain such words.
  A refused page is asked about once more without its words.

## The shortcut

macOS lets several apps register one shortcut and tells none of them. Only an app that asks for it exclusively keeps it
from the others, and that is what `mac.can_have_command_shift` finds out, by asking for the same for a moment. Tasteprint
does not take it exclusively itself. When another app shares it, both react.

The shortcut belongs to the library window, and the bar has a window only while it is open. With two windows, even hidden
ones, `ui` wakes up sixty times a second. With one it sleeps until something happens, which matters for an app that runs all
day.

`ui` reports closing the window and quitting the app alike, and at that moment the window looks the same in both cases. So
closing does not go through `ui`: `mac.hear_close` answers for the window, with no, and the app hides it. That covers the red
button, ⌘W and Close All. What `ui` still reports, as `Leave`, always means quitting: ⌘Q, Quit in the Dock, or logging out.

## Tied to Blood 0.0.22

- The `mcp` package is newer than the release, so `tasteprint/package.blood` pins a commit. Its stdio loop does not build
  on 0.0.22, so `server.blood` has its own.
- Blood's full-text search has no `OR` and no ranking, so `library.blood` does both.
- `ui` reports closing a window and quitting the app alike, so `mac.hear_close` hears of closing first.
- `ui` drops the right mouse button. `mac.hear_right_clicks` adds a method to its view class, `UiMetalView`. If that is
  ever renamed, a click with Control still opens the menu.
- `ui` only tells macOS about the cursor of its own fields, so `compose` in `pen.blood` does it for the note. Accents and
  writing systems such as Chinese need that.
- `View.on_input` does nothing inside a box that is still open. It has to come right after it.
- `ui` mixes colours by their light, so an even fade looks uneven. `fade` in `look.blood` bends it.
