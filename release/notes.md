**Good pictures stay, and a post on X is saved once**
- Fixed: Pinterest now and then shows its start page instead of a pin, and that took the place of a good picture. Now the good one stays, and the save tells you what happened. Press R to try again.
- Fixed: the same post on X could be saved twice, because X gives every link it shares another ending. This also works for posts you saved before.

Agents that are already running get the new version once you restart them.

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
