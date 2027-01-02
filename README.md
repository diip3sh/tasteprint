<p align="center">
  <img src="docs/media/icon.png" width="128" alt="Tasteprint icon: a popsicle with a fingerprint and a bite taken out">
</p>

<h1 align="center">Tasteprint</h1>

<p align="center">
  Save the design you like. Claude designs with it.<br>
  A Mac app that keeps your references, and what you liked about them, in one place.
</p>

<p align="center">
  <a href="https://cdn.jsdelivr.net/gh/diip3sh/tasteprint@main/docs/media/tasteprint.mp4">
    <img src="docs/media/tasteprint.webp" width="800" alt="A page is saved with the note 'love these dots', lands in a library of saved designs, and is used with two others for a new pricing page">
  </a>
  <br>
  <sub><a href="https://cdn.jsdelivr.net/gh/diip3sh/tasteprint@main/docs/media/tasteprint.mp4">Watch with sound</a> (15 seconds). The pricing page was drawn for the video.</sub>
</p>

## How it works

1. **Save.** Copy a link or an image in any app and press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>K</kbd>. Type what you like about it and press
   Return. You can carry on right away, because the page is captured in the background.
2. **Browse.** Your library shows only pictures. Point at one to read your note or play its video.
3. **Design.** Ask Claude for something "in my taste". It looks through your saves and notes before it starts.

## Install

```sh
brew install --cask diip3sh/tap/tasteprint
```

Then open Tasteprint from Applications, copy a link and press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>K</kbd>.

| You need | For |
| --- | --- |
| A Mac with Apple silicon and macOS 15 or later | Everything except automatic labels |
| macOS 27 with Apple Intelligence on | Automatic headings, kinds and tags |

> [!NOTE]
> Tasteprint is not notarised, which means Apple has not checked it for malware. macOS normally blocks such apps, so the
> install removes the download mark that causes this, and tells you when it has.

**To update**, run `brew update && brew upgrade --cask tasteprint`. This closes Tasteprint and keeps your saves.

<details>
<summary><b>Updating from Magpie, the app's old name</b></summary>

Homebrew asks you to trust an app that has a new name, so there is one more step:

```sh
brew update
brew trust --cask diip3sh/tap/tasteprint
brew upgrade --cask tasteprint
```

If you use Claude Code, give it the new name too:

```sh
claude mcp remove --scope user magpie
claude mcp add --scope user tasteprint -- /Applications/Tasteprint.app/Contents/MacOS/tasteprint mcp
```

Your saves stay where they are, and Tasteprint finds them.

</details>

## Connect Claude

Run this once for Claude Code, then start a new session:

```sh
claude mcp add --scope user tasteprint -- /Applications/Tasteprint.app/Contents/MacOS/tasteprint mcp
```

Now you can ask for things like:

- "Design a pricing page in my taste."
- "Find my saves with big type and show me what they have in common."
- "Save this link, and note that I like the spacing."

**To show Claude one save**, right-click it and choose Copy for Claude, or press ⇧⌘C. Paste it in the chat, and Claude looks
at that save and no other.

| Claude can | Claude can't |
| --- | --- |
| Read your taste, notes and saves, and look at the pictures | Rewrite or delete your notes |
| Search by words, kind and tags | Change a kind or tag that you set |
| Save links, and add its own tags and descriptions | Delete a save |

Tasteprint does not have to be open for this. Other agents that support MCP can use it too: the command is
`/Applications/Tasteprint.app/Contents/MacOS/tasteprint` with the argument `mcp`.

**Tell Claude your taste in your own words.** Open `taste.md` in [your library folder](#your-files-and-privacy) and write what you
like and avoid, such as "Quiet interfaces, one accent colour, motion under 250 ms". Claude reads this first, and it counts for
more than anything Tasteprint works out from your saves.

## What gets saved

| You save | Tasteprint keeps |
| --- | --- |
| A web page | Up to six screenshots, colours, fonts, corners, shadows, motion, CSS variables and the text |
| A post or project, such as on X, Bluesky or Dribbble | Up to eight of its pictures and videos, the words and who made it |
| A video | The file, a still, and up to four key frames that show what happens in it |
| A Figma file that anyone can open | Its cover, the parts of its canvas, and the whole canvas |
| A picture | The picture itself, and its colours |

**Labels.** The model built into macOS 27 looks at each save and adds a heading, a kind, tags and what is worth keeping. It also
says so when the picture shows a login form or a cookie notice instead of the design. It runs on your Mac. If a kind or a tag
is wrong, change it on the save's page, and yours stays, even after you capture the page again.

**Suggested notes.** Until you write a note, what the model would keep stands faintly in its place. Press Tab to keep it, or type
to replace it. Claude is told that you only agreed with such a note, so it counts for less than one you wrote. Change a word,
and it is yours.

**Limits**

- Pictures can be up to 25 MB each, and videos up to 60 MB each.
- YouTube, Vimeo, Instagram, TikTok, Threads, LinkedIn and Loom do not share their videos, so you get stills.
- Pages that need you to sign in can't be captured. The save tells you when that happens.

## Find and organise

- **Filter by kind:** website, gallery, app, component, motion, type, brand, graphic, tool or article.
- **Search** covers notes, headings, tags, fonts, links and the words on the page.
- **Find similar saves:** right-click a save and choose Show similar, or press S. The saves most like it open beside the
  library, the closest first. Right-click one of those to go on from there.
- **Save from the library** by pasting a link into the search box, or with the + button.
- **Save the same link again** and your new note is added to the one you wrote before.

Closing the window keeps Tasteprint running, so <kbd>⇧</kbd><kbd>⌘</kbd><kbd>K</kbd> still works. The popsicle in the menu bar opens the
save bar too. To quit, press <kbd>⌘</kbd><kbd>Q</kbd>.

## Keyboard shortcuts

The ones to know are **⇧⌘K** to save from any app, **/** to search, and **⌘K** for a menu of everything you can do with a save.

<details>
<summary><b>All shortcuts</b></summary>

**In the save bar**

| Key | What it does |
| --- | --- |
| Return | Save |
| ⌘Return | Save and open the library |
| Escape | Close without saving |

**In the library**

| Key | What it does |
| --- | --- |
| Arrows, then Return | Choose a save and open it |
| 1 to 9 | Show one kind |
| 0 | Show everything |
| / or ⌘F | Search |
| ⌘V | Save what you copied |
| ⌘+ and ⌘− | Larger or smaller pictures |

**On a save's page**

| Key | What it does |
| --- | --- |
| ← and →, or K and J | The save before or after |
| ↑ and ↓ | Its other pictures |
| Tab | Keep the suggested note |
| Space | Play or pause the video |
| M | Turn the video's sound on or off |
| , and . | The key frame before or after |
| Escape | Back to the library |

**In both**

| Key | What it does |
| --- | --- |
| E, C, T | Edit the note, the kind or the tags |
| S | Show similar saves, or hide them |
| O | Open the page |
| ⌘C | Copy the link |
| ⇧⌘C | Copy for Claude |
| F | Show the files |
| R | Capture again |
| ⌘⌫ | Delete, after asking |
| ⌘K or right-click | A menu with all of these |

</details>

## Your files and privacy

Everything you save stays on your Mac, in `~/Library/Application Support/Tasteprint`. If you used the app when it was called Magpie,
your library is in the `Magpie` folder beside it.

Tasteprint goes online only to visit what you save. If you connect Claude or another agent, it can read your saves and notes,
and what it reads is sent to the company that runs it.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| ⇧⌘K does nothing | Another app may be using it, and the library window says so. Quit that app, or save with the popsicle in the menu bar. |
| No headings or tags | These need macOS 27 with Apple Intelligence on. Everything else works without them. |
| The picture shows a cookie notice or did not load | Press R to capture the page again. If that doesn't help, copy a screenshot and save that instead. |
| A save says the site showed another page | The post or pin may be gone, or the site was busy. Press R to try again. The last good picture stays until that works. |
| Homebrew refuses to update | If you had Magpie, follow [the steps for its new name](#install). |
| Claude can't find your saves | Start a new Claude session after connecting it. |

To start Tasteprint when you log in, add it in System Settings, under General, Login Items.

## Use it from the terminal

The commands are inside the app, so give them a short name first. Add this line to `~/.zshrc` and open a new terminal window:

```sh
alias tasteprint=/Applications/Tasteprint.app/Contents/MacOS/tasteprint
```

| Command | What it does |
| --- | --- |
| `tasteprint` | Open the app |
| `tasteprint hidden` | Open the app with only its menu bar icon |
| `tasteprint save <link> [note]` | Save a link |
| `tasteprint search [words]` | List what matches, or your newest saves |
| `tasteprint work` | Capture and label everything that is waiting |
| `tasteprint mcp` | Give an agent access to the library |

Set `TASTEPRINT_HOME` to use a different library folder.

## For developers

Tasteprint is written in [Blood](https://github.com/anomalyco/blood).

- [Development](docs/development.md): build it, test it and make a release
- [Architecture](docs/architecture.md): how the parts fit together, and why
- [Design direction](design/direction.md): how it should look, and why

## Credits

**Icons** are based on Solar by 480 Design (CC BY 4.0), changed by [icons-d2](https://icons.d2studio.dev). See the
[full credits](design/mock/icons/CREDITS.md).

**The saves in the video** belong to the people who made them:

- The [pink page with the dotted dog](https://x.com/uixhassan/status/2137016254086942912) and the
  [green page](https://x.com/uixhassan/status/2137575128129061244), by Hassan ([@uixhassan](https://x.com/uixhassan))
- The [Formula 1 concept](https://x.com/ozkanhancioglu/status/2137492794633540054), by ozkan
  ([@ozkanhancioglu](https://x.com/ozkanhancioglu))
- [Shopify Expo Mode](https://recent.design/i/0l89gp5) and the
  [Apple Music sound logo](https://recent.design/i/5ac3ri1-apple-music-sound-logo), found on Recent
- [affectUI components](https://www.affectui.com/components)
