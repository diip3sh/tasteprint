# Magpie

Magpie keeps the design you like, on your own Mac. Copy a link, press ⇧⌘K, and say what you like about it. Magpie saves
pictures, videos, colours and fonts from the page, and gives it a heading and tags. Claude and other AI agents can then
search your collection and work from your taste.

Point at a picture in the library to read your note. Closing the window keeps Magpie running, so ⇧⌘K still works. ⌘Q quits.

## Install

```sh
brew install --cask @OWNER@/tap/magpie
```

It needs a Mac with Apple silicon and macOS 15 or later. Headings and tags need macOS 27 with Apple Intelligence on.
Everything else works without them.

**Magpie is not notarised by Apple**, so Apple has not checked it for malware. macOS blocks such apps when they are
downloaded. The install removes the download mark from Magpie, so that it opens, and tells you so at the end. Only install
it if you trust the person who sent you here.

## Use it with Claude Code

```sh
claude mcp add --scope user magpie -- /Applications/Magpie.app/Contents/MacOS/magpie mcp
```

Then ask for something like "design a pricing page in my taste".

## Your data

Everything you save stays in `~/Library/Application Support/Magpie`. Magpie goes online only to visit what you
save. An AI agent you connect can read your saves.

## Update and remove

```sh
brew update && brew upgrade --cask magpie
brew uninstall --cask magpie
```

An update closes Magpie. If it does not come back by itself, open it again. Updating or removing Magpie keeps your saves.

## Credits

Icons: based on [Solar by 480 Design](https://www.figma.com/community/file/1166831539721848736), licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), modified by icons-d2.
