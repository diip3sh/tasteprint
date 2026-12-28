**Magpie is now called Tasteprint**
- Your saves, notes and tags stay as they are, in the folder they are in now.
- Agents need the new name once. For Claude Code:
  `claude mcp remove --scope user magpie`
  `claude mcp add --scope user tasteprint -- /Applications/Tasteprint.app/Contents/MacOS/tasteprint mcp`
- If you open the app at login, add Tasteprint in System Settings and remove Magpie.

Install: `brew install --cask @OWNER@/tap/tasteprint`
Update from Magpie: `brew update && brew upgrade --cask`

Tasteprint is not notarised by Apple. The install removes the download mark so that it opens.
