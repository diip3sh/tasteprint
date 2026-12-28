**A new icon**
- Tasteprint has an icon of its own: a popsicle with a fingerprint in it and a bite out of it. It is in the menu bar and the empty library too.
- The ring round the selected save and the text cursor are now popsicle red.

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
