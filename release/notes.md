**Smooth videos, better labels for them, and suggested notes**
- Videos play at their own speed, up to 60 frames a second, and stay smooth while you scroll.
- "Copy for Claude" in the menu of a save, or ⇧⌘C. Paste it in a chat, and Claude looks at that save and no other.
- Headings and tags of a video now come from all its key frames, not only the first. A direct link to a video is no longer called "File on …".
- Until you write a note, Tasteprint suggests one. Press Tab to keep it, or type your own. Claude is told which notes you wrote and which you only accepted.
- A page that is being captured can no longer open other apps on your Mac.
- When Claude saves a link that you already have, your note stays as it is.

Saves you already have keep their headings. To get a new one, open the save, press ⌘K and choose Read again.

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
