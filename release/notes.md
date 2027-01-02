**Similar saves side by side, and Claude finds more of what you saved**
- Right-click a save and choose Show similar, or press S. The saves most like it open at the right, the closest first. Right-click one of those to go on from there. It all happens on your Mac.
- Claude and other agents find far more. They get every save that fits some of their words, the best first, and not only saves that have every word.
- Headings, kinds and tags of new saves are more accurate.
- A Pinterest save no longer takes in other people's pins from the same page.
- Fixed: after you closed a right-click menu, a key such as E or ⌘⌫ could act on that save and not on the one you had chosen.

A Pinterest save from before may still show someone else's pin. Open it and press R to capture it again.
Agents that are already running get the new search once you restart them.

Install: `brew install --cask @OWNER@/tap/tasteprint`
Update: `brew update && brew upgrade --cask tasteprint`

Update from Magpie, as the app was called before 0.3.0:
`brew update`
`brew trust --cask @OWNER@/tap/tasteprint`
`brew upgrade --cask tasteprint`
Then give agents the new name once. For Claude Code:
`claude mcp remove --scope user magpie`
`claude mcp add --scope user tasteprint -- /Applications/Tasteprint.app/Contents/MacOS/tasteprint mcp`

Tasteprint is not notarised by Apple. The install removes the download mark so that it opens.
