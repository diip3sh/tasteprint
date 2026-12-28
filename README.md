# Tasteprint

A Mac app that keeps the design work you like, and lets Claude use it as reference.

Copy a link or an image, press **⇧⌘K** in any app, type what you like about it, and press Return. The library shows only
pictures. Point at one, or choose it with the arrows, to read your note. A video plays while you point at it. Escape
closes the bar without saving, and ⌘Return also opens the library. A link you saved before gets the new note as well.
Pasting a link into the search box opens the same bar.

Tasteprint captures it in the background, and stores what the link is about:

- a web page: up to six screenshots, its colours, type, corners, shadows, transitions, keyframes, CSS variables and text
- a post, such as on X or Bluesky, or a project, such as on Dribbble: its own pictures and videos, its words and its author
- a video: the file, a still, and up to four key frames that show what happens in it
- a Figma file, or a picture or video by itself

Pictures can be up to 25 MB each and videos up to 60 MB each, and up to eight are taken from one post. YouTube, Vimeo,
Instagram, TikTok, Threads, LinkedIn and Loom keep their videos to themselves, so from there you get stills. What a site
only shows to people who sign in is not captured, and the item says so.

Then the model that comes with macOS 27 looks at it and adds a heading, a kind, tags and what is worth keeping, and says
so if the picture shows a login form or a cookie notice instead of the design. The model runs on your Mac, and nothing is
sent anywhere. Without it, everything else works.

You can filter by kind, and search finds everything else: notes, headings, tags, fonts and the words on the page. When a
kind or a tag is wrong, change it on the page of the save. Yours replace the model's for good, also after you capture or
read it again.

Closing the window keeps Tasteprint running, so ⇧⌘K still works. ⌘Q quits.

If another app has ⇧⌘K to itself, the library window says so. The popsicle in the menu bar always opens the bar.

## Keys

| Where | Key | What it does |
| --- | --- | --- |
| Anywhere | ⇧⌘K | Save what you copied |
| Library | arrows, Return | Choose a save and open it |
| | 1 to 9, 0 | Show one kind, show everything |
| | / or ⌘F | Search |
| | ⌘V | Save what you copied |
| | ⌘+ and ⌘− | Fewer and larger, or more and smaller pictures |
| On a save | ← and →, or K and J | The save before and after |
| | ↑ and ↓ | Its other pictures |
| | Space, M | Pause the video, turn its sound on |
| | , and . | The key frame before and after |
| | Escape | Back |
| Both | E, C, T | Edit the note, the kind, the tags |
| | O, ⌘C, F | Open the page, copy the link, show the files |
| | R | Capture again |
| | ⌘⌫ | Delete, after asking |
| | ⌘K | The menu with all of these. The right mouse button opens it too. |

## Install

```sh
brew install --cask diip3sh/tap/tasteprint
```

It needs a Mac with Apple silicon and macOS 15 or later. Headings and tags need macOS 27 with Apple Intelligence on. It is
not notarised by Apple, so the install removes the download mark and says so.

## Build it yourself

Needs [Blood](https://github.com/anomalyco/blood) 0.0.22 in `~/.blood/bin`.

```sh
./build.sh
cp -R build/Tasteprint.app /Applications/
```

To update, quit Tasteprint and delete the old copy first: `rm -rf /Applications/Tasteprint.app`. Your library is kept elsewhere.

## Release

To make a release, raise `CFBundleShortVersionString` and
`CFBundleVersion` in `app/Info.plist` and the version in `tasteprint/server.blood`, say what is new in `release/notes.md`, then:

```sh
OWNER=diip3sh ./release.sh           # makes the files in build/release
OWNER=diip3sh ./release.sh publish   # also puts them online
```

The cask and the page people see are in `release/`.

## Connect Claude

```sh
claude mcp add --scope user tasteprint -- /Applications/Tasteprint.app/Contents/MacOS/tasteprint mcp
```

The app does not have to be open. Claude can read your taste profile, search the library by words, kind and tags, look at
the pictures, save links, and describe and tag what it sees. It cannot change your notes.

## Commands

```
tasteprint                      open the app
tasteprint hidden               open the app with only its menu bar item, such as at login
tasteprint save <link> [note]   save a link
tasteprint search [words]       list what matches, or the newest items
tasteprint work                 capture and read everything that is waiting
tasteprint mcp                  serve the library to an agent over stdio
```

## Your files

Everything is in `~/Library/Application Support/Tasteprint`, or in `Magpie` beside it if you used the app under that name. Write what you like and avoid in `taste.md` there: Claude reads
it first. Set `TASTEPRINT_HOME` to use another folder.

## Tests

```sh
blood test library && blood test capture && blood test reader && blood test mac && blood test tasteprint
```

To write pictures of every screen to a folder, set `TASTEPRINT_GALLERY` to it and `TASTEPRINT_HOME` to a copy of a library with at
least three items, and run `blood test tasteprint --release -k render`. The tests that draw made-up saves also need pictures in
`design/`, which are not in the repository because they are other people's work.

See [docs/architecture.md](docs/architecture.md) for how it fits together.
[design/direction.md](design/direction.md) says how it should look and why.

The icons are based on Solar by 480 Design (CC BY 4.0), changed by [icons-d2](https://icons.d2studio.dev). See
[design/mock/icons/CREDITS.md](design/mock/icons/CREDITS.md).
