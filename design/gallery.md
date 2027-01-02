# The library as a gallery (built for 0.2.0)

Modelled on [recent.design](https://recent.design), with filters on top, words only with the pointer or the keyboard, and saves that stay put. It uses the filled icons of the set. The mock-up that drew it holds the placing rules as code, as `tasteprint/grid.blood` does now.

**The pictures are not in the repository.** They hold other people's sites and work, so links into `stills`, `proof` and `app`, to `references.html` and to the mock-ups in `mock` lead nowhere here. Every value and rule is in the text.

## Measured on recent.design, 2026-12-25, at 1440 × 900

| | Rest | Pointer on the picture | Keyboard focus |
|---|---|---|---|
| Card | Corner 8, edge 1 px black 6.3% inside, ground grey until loaded | Nothing moves, grows or darkens. The pointer becomes a magnifier | 2 px blue ring, 2 px away |
| Top right | Number of pictures, if several | A Save button fades in over 120 ms. The number fades out in its place | Save, as with the pointer |
| Maker, bottom left | 28, people round, companies square | The same | Own stop |
| Arrow, bottom right | 28 round, black 44.7%, white inner edge 16% | The same. On the arrow itself: black 48.6%, 180 ms | Own stop |
| Pressed | | The card shrinks to 97%, 120 ms | |

- No title or note appears anywhere in the gallery. Four Tab stops per card. Arrow keys only scroll.
- Films play silently whenever they are in view, about ten at once, with or without the pointer. Out of view they stop.
- Pictures lie between 3 : 4 and about 2 : 1.
- Columns: 4 from about 1280, 3 below, 2 at 640, 1 at 390. At most 340 wide.
- Pills: 28 high, 12 at the sides, 8 apart, 13 px, one weight. Only the fill says which is chosen.
- There is no dark version.
- All curves are cubic-bezier(0.2, 0, 0, 1).

## Rules for Tasteprint

**Columns.** Edge 24, gaps 12 both ways, corner 8. As many as come nearest to 264 wide, at least 2. While there are few saves, fewer and larger: 2 columns up to four saves, 3 up to nine. Never wider than 560. ⌘+ and ⌘− take away or add one column, down to 180 wide. The choice is kept as a width, so a wider window gets more columns and not larger pictures.

**Shape.** Whole picture between 3 : 4 and 2 : 1. Taller is cut from the top, wider from the middle. A save without a picture is 16 : 10, the shape of a page capture, or as tall as its words need.

**Order.** Built from the oldest save up. Each goes on top of the column that is shortest at that moment, the left one in a tie. So a new save lies on top of one column and only that column moves down. No save changes column. When a capture finishes, only what is below it in its column moves. The places are worked out again when the number of columns, the filter or the search changes.
Cost: the newest is always at the top of a column, but not always the left one.

**Arrow keys.** ↑ ↓ stay in the column. ← → go to the card beside the middle of the present one, and keep that height, so → then ← comes back. With nothing chosen, the first press takes the newest, or the first one in view after scrolling. On an open save ← → stay "next and previous by age".

**On a picture, at rest.** All marks are 28 high, black 60% with a white 16% inner edge, 12 from the edges. 60% and not 45% because digits need 4.5 to 1: on pure white it gives 5.7. An icon in a mark is 16, 7 from the left end and 4 from the number, which ends 10 from the right end.
- Bottom left: the maker, always a circle. An image that is filled to its edges fills it. A logo that can be seen through is 18 on a white disc, or on a near-black one if the logo itself is white. An icon under 48 pixels is not used. If there is none, nothing stands there.
- Bottom right: `round-arrow-right-up`, only if there is a source. Its own disc is the button.
- Top right, one mark at most: the number of pictures if their maker put several there, otherwise the length of a film, or "GIF". `gallery-round` stands before the number and `play` before the length. A video of which only a still was kept has no length and no mark. The stops of a scrolled page, the key frames of a film and the card of a post are not counted. Otherwise nearly every save would carry a number.

**Pointer on it, or chosen with the keyboard.** The note (15 / 20 semibold, white) and the heading (13 / 18, white 82%) stand at the bottom left, and the maker gives way to them, as the number gives way to Save on the site. Three lines at most: two for the note, or two for the heading if the note has one. Without a note: heading, then tags. Under them the picture darkens to 92%, from 10 above the first line down, and clears in the 56 above that. It was 76% in the stills, and there the text in a film could be read through the note. On pure white the words have at least 12 to 1. In over 120 ms, out over 150. With a key at once, plus the blue ring. Using the arrow keys puts away the words under a resting pointer until it moves.
VoiceOver reads for every card: note, heading, kind, film or number of pictures, state.

**No picture yet.** Same places: words at the bottom left, dots above them that end before the words, arrow at the bottom right. The dots thicken from the top, here and on the item page, so the sparse ones are beside the words. Failed: note or address, why, and Try again in the arrow's row.

**Film.** Plays silently once the pointer has rested on it for 150 ms, one at a time, and stops when it leaves. Not with Reduce Motion. Measured with a film of 1920 × 1080 at card size: first frame about 0.3 s after opening, then about 8% of one core while it plays (without drawing). Nothing when the pointer is elsewhere. Reuses the player of the item page, and goes on from the same moment when the save is opened.

**Similar.** A column at the right, as wide as the facts on a page (284), so both have their pictures and words in the same place. A line of 1 and 24 on each side set it apart. Two columns of pictures without words or marks: how alike they look is the point, and at 136 wide words would cover that. Filled from the top, each under the shorter column, so the closest are the highest. The save they are like keeps the ring in the library. Under the pointer a picture gets a grey ring in the same place, because it can be opened. It opens and closes without moving, with a key and with the mouse.

**Pills.** As on the site: fill only, one weight, so nothing shifts when another is chosen. Chosen: text colour with page-coloured words, at once and without a fade. An icon of 16 stands before the word, 9 from the left end and 6 from the word, which ends 12 from the right end. It has the colour of the word. As many pills as fit are shown, counted with their icons, and the rest is under More, which never holds a single kind. In a narrow window the search field goes from 224 down to 176. Search and + take the same round shape. On the item page, back, … and the arrow of Open page are such discs too.

**Not taken over:** Save, the sort menu, the magnifier pointer, all films at once, the shrinking on press (our picture already grows into the item), the white page (ours is `#F7F7F5` on every screen).

**Outside `tasteprint/`:** `capture/` keeps the author's image of a post or the icon of a site as `face.png`, and `library/` names it in `Evidence.face`. Saves from before 0.2.0 have none. If their post was drawn as a card, the author is cut out of that.
