# Tasteprint

Tasteprint keeps the design you like, on your own Mac. Copy a link, press ⇧⌘K, and say what you like about it. Tasteprint saves
pictures, videos, colours and fonts from the page, and gives it a heading and tags. Claude and other AI agents can then
search your collection and work from your taste.

Point at a picture in the library to read your note. Closing the window keeps Tasteprint running, so ⇧⌘K still works. ⌘Q quits.

## Install

```sh
brew install --cask @OWNER@/tap/tasteprint
```

It needs a Mac with Apple silicon and macOS 15 or later. Headings and tags need macOS 27 with Apple Intelligence on.
Everything else works without them.

**Tasteprint is not notarised by Apple**, so Apple has not checked it for malware. macOS blocks such apps when they are
downloaded. The install removes the download mark from Tasteprint, so that it opens, and tells you so at the end. Only install
it if you trust the person who sent you here.

## Use it with Claude Code

```sh
claude mcp add --scope user tasteprint -- /Applications/Tasteprint.app/Contents/MacOS/tasteprint mcp
```

Then ask for something like "design a pricing page in my taste".

## Your data

Everything you save stays in `~/Library/Application Support/Tasteprint`, or in `Magpie` beside it if you used the app
under that name. Tasteprint goes online only to visit what you
save. An AI agent you connect can read your saves.

## Update and remove

```sh
brew update && brew upgrade --cask tasteprint
brew uninstall --cask tasteprint
```

If you still have Magpie, as the app was called before, update with these instead. Homebrew asks you to trust an app that has a
new name:

```sh
brew update
brew trust --cask @OWNER@/tap/tasteprint
brew upgrade --cask tasteprint
```

An update closes Tasteprint. If it does not come back by itself, open it again. Updating or removing Tasteprint keeps your saves.

## Credits

Icons: based on [Solar by 480 Design](https://www.figma.com/community/file/1166831539721848736), licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), modified by icons-d2.
