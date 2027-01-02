# Tasteprint: the direction

One idea: **the things you saved are the only loud thing on screen.** Everything Tasteprint draws around them has to earn its place, and most of it is quiet.

It was shown first in [references.html](references.html), which opens with the screens. The mock-ups are drawn by [mock/magpie.html](mock/magpie.html) from the values below. The parts I was unsure of have been drawn in Blood, and those pictures are in [proof](proof).

**The pictures are not in the repository.** They hold other people's sites and work, so links into `stills`, `proof` and `app`, to `references.html` and to the mock-ups in `mock` lead nowhere here. Every value and rule is in the text.

**The library has changed since.** In 0.2.0 it is a gallery in columns, with nothing under the pictures. Its rules are in [gallery.md](gallery.md), and what they replace is marked here.

Contents: [1 What Linear says](#1-what-linear-says-and-what-i-take-from-it) · [2 Emphasis per screen](#2-emphasis-screen-by-screen) · [3 Values](#3-values) · [4 Every element](#4-every-element) · [5 Motion](#5-motion) · [6 Keyboard](#6-keyboard) · [7 Drawing it in Blood](#7-drawing-it-in-blood) · [8 Decided](#8-decided)

---

## 1. What Linear says, and what I take from it

The left column is what they wrote. The right column is mine, not theirs.

| Linear says | So Tasteprint |
|---|---|
| **"Don't compete for attention you haven't earned."** Not every element "should carry equal visual weight": what is central to the task stays in focus, and what helps you find your way should recede. Their sidebar became "a few notches dimmer". [A calmer interface for a product in motion, 2026](https://linear.app/now/behind-the-latest-design-refresh) | Saved pictures keep full colour and contrast. Tasteprint's own surfaces have almost no colour, and its text has three brightness levels, so I can say which level each word gets. |
| **"Structure should be felt not seen."** Their dividing lines had "quietly proliferated", so they softened and removed them. [Same post](https://linear.app/now/behind-the-latest-design-refresh) | No divider lines at all. Groups are made with space. The one line left is the 1 pt edge on a picture, because a white page on a white window would otherwise have no edge. |
| They moved from a cool blue hue toward "a warmer gray that still feels crisp, but less saturated", and warn that too warm looks muddy. [Same post](https://linear.app/now/behind-the-latest-design-refresh) | Greys lean warm by one to seven steps out of 255. You notice it next to a pure grey, and not otherwise. |
| A theme used to need 98 variables. Now it needs three: base colour, accent colour and contrast. [How we redesigned the Linear UI, 2024](https://linear.app/now/how-we-redesigned-the-linear-ui) | Twelve named colours per theme plus one tone for the dots, and nothing else may be used. |
| Alignment is not something "you'll immediately see" but something "you'll feel after a few minutes". [Same post](https://linear.app/now/how-we-redesigned-the-linear-ui) | Two edges, 24 pt from each side of the window, and everything in the content sits on them. |
| One of three buttons darkened instantly instead of "fading out over 150 milliseconds", and they treat that as a bug. [Quality Wednesdays, 2025](https://linear.app/now/quality-wednesdays) | One hover rule for the whole app: on at once, off over 150 ms. |
| "You can take almost every action in Linear without lifting your fingers off of the keyboard", and menus teach the shortcuts. [Invisible details, 2020](https://linear.app/now/invisible-details) | Every action has a key, and both menus in the app show the key beside each row. |
| Refraction "can make dense professional interfaces harder to read"; they wanted "purpose-built, disciplined, and designed for sustained focus". [Linear's Liquid Glass, 2025](https://linear.app/now/linear-liquid-glass) | Solid surfaces. No blur or glass behind text, although Blood can do both. |
| The hard part is knowing "what and how something should exist at all". [Output isn't design, 2026](https://linear.app/now/output-isn-t-design) | Every element in section 4 has a reason beside it. What had no reason is listed there too, under "Left out". |
| "Don't invent terms if possible." "Say no to busy work." "Simple first, then powerful." [The Linear Method](https://linear.app/method/introduction) | Filters say Websites, Tools, Type. You never have to file, tag or name anything to save it. |
| They don't show a hand cursor over links, so the app feels native. [Settings are not a design failure, 2022](https://linear.app/now/settings-are-not-a-design-failure) | The arrow cursor stays an arrow everywhere. |

**What I saw in the product, which they do not claim in writing.** In their screenshots, white text is kept for the active thing, inactive items are grey, and section labels are greyer still. Colour appears almost only in small status marks. Their public site's stylesheet sets the hover fade-in to 0 s and the fade-out to 0.15 s.

**What is not taken.** No Linear logo, marks, illustrations, indigo accent, Inter typeface or sidebar layout.

### Tasteprint's own character

It comes from what you have already saved, and both parts have a job.

1. **Bold means you wrote it.** Your note is the only semibold text in the app. Whatever a page, the app or the model wrote is regular and dimmer. A suggestion you agreed with is as bright as a note and still regular. You can tell your words from the rest without a label.
2. **Dither means not finished yet.** Dots appear while a page is being captured, and give way to the picture. The empty library has a popsicle made of the same dots. They appear nowhere else.

---

## 2. Emphasis, screen by screen

**First** is what you see in the first moment. **Second** is what you read next. **Quiet** is there when you look for it.

| Screen | First | Second | Quiet |
|---|---|---|---|
| **Library** | The pictures. Made by size (most of the window) and by being the only colour. | On the picture you point at or chose with a key: your note, white and the only heavy weight, at 15 pt. | Makers, arrows and marks on the pictures, all 28 high and in the corners. Filters, search and +, in the dimmer text level on barely raised surfaces. Only the filter in use is filled. |
| **One item** | One picture, 756 pt wide of 1120, however many files there are. | Your note, 22 pt semibold, the only bright text in the column. | The strip with the other files, 48 pt high. Heading, kind, site, date, tags, colours, type, corners and motion. All regular, at the second or third text level, 15 pt down to 12. The colour strip is the exception, because colour is the fact it states. |
| **⌘⇧K bar** | The note you are typing, 17 pt semibold, with the blue caret. | The site being saved, in a grey chip. This is a check, not a question. | "↩ Save", third text level. |
| **Empty** | The dotted popsicle, the only thing with colour. | "Nothing saved yet", 15 pt medium. | How to save: one sentence with three keycaps. |
| **Capturing** | Nothing new. Your finished pictures stay first. | Your note, already in its final place. | The dots, about 1.5 to 1 against their card, and "Capturing, 34 s". |
| **Failed** | Nothing new. | "Couldn't open this page." in the danger colour. Only these words are coloured, never the card. | The reason, then a Try again button. |

Test for any later change: blur the screenshot until you cannot read it. If something other than a saved picture stands out, it is too loud.

---

## 3. Values

### Colour

| Name | Dark | Light | Used for |
|---|---|---|---|
| page | `#111110` | `#F7F7F5` | The window |
| raised | `#1B1B1A` | `#FFFFFF` | The bar, the menus, a card with no picture yet; the search field in dark |
| hover | `#232321` | `#EEEEEB` | Under the pointer; the search field in light |
| selected | `#2B2B29` | `#E6E6E2` | Active filter, chip, small buttons, + |
| pill | `#232321` | `#EBEBE8` | Filters and the search field in the library |
| pill, pointed at | `#2B2B29` | `#E2E2DE` | |
| disc | `#30302F` | `#D8D8D6` | +, back, …, the arrow of Open page: the text colour at 14% |
| disc, pointed at | `#3D3D3C` | `#CBCBC9` | |
| line | `#292928` | `#DEDEDD` | Picture edge |
| line, raised | `#323231` | `#E6E6E6` | Edge of the bar and the menus, keycaps |
| line, strong | `#545453` | `#ADADAC` | Picture edge under the pointer |
| text | `#EEEDEA` | `#1B1A18` | Your note, the ground of the active filter, menu rows, the words on a button |
| second | `#A8A6A1` | `#5C5A55` | Headings, facts, filters that are not active, icons |
| third | `#8B8984` | `#6B6964` | Labels, hints, the quiet second line in the library, the ring in the strip |
| candy | `#FF5F6B` | `#DB1F4C` | See below |
| danger | `#EF8A76` | `#B23A24` | The first words of a failure, nothing else |

The capture dots use one more tone that is never used for text: `#3A3A37` dark, `#CDCBC4` light.

**Lines are solid colours on purpose.** Blood mixes see-through colours in linear light, which is brighter than the way a browser does it. "White at 10%" came out as `#595959` when I drew it, more than twice as strong as meant.

**Candy red** is the popsicle of the icon. It is allowed in three places: the popsicle of the empty library, the ring round the save you have selected with the keyboard, and the text caret. It is never a button, link, badge or background, and never words: red words are a failure, in danger.

### Contrast, calculated

WCAG ratios. Body text needs 4.5. A ring or an icon needs 3.

| Dark | on page | on raised | on hover | on selected |
|---|---|---|---|---|
| text | 16.1 | 14.7 | 13.5 | 12.1 |
| second | 7.8 | 7.1 | 6.5 | 5.8 |
| third | 5.4 | 4.9 | 4.5 | **4.1, not allowed** |
| candy | 6.4 | 5.8 | 5.3 | 4.8 |
| danger | 7.7 | 7.0 | 6.4 | 5.8 |

| Light | on page | on raised | on hover | on selected |
|---|---|---|---|---|
| text | 16.2 | 17.4 | 15.0 | 13.9 |
| second | 6.4 | 6.9 | 5.9 | 5.5 |
| third | 5.1 | 5.5 | 4.7 | **4.4, not allowed** |
| candy | 4.5 | 4.9 | 4.2 | 3.9 |
| danger | 5.6 | 6.0 | 5.1 | 4.8 |

So there is one rule to remember: **third-level text never sits on the selected surface.** The chip, the active filter and the highlighted menu row use text or second.

### Type

One family, SF Pro, the Mac's own. Each weight has one job:

- **Semibold** is your words, anywhere they appear.
- **Medium** is what is active or can be pressed: the active filter, a filled button, "Nothing saved yet", the letters on a keycap.
- **Regular** is everything else.

| Size / line | Weight and level | Used for |
|---|---|---|
| 22 / 28 | Semibold, text | Your note on an item |
| 17 / 24 | Semibold, text | Your note in the bar; a long note on an item |
| 17 / 24 | Regular, text or third | The link you type in the bar, and its questions |
| 15 / 20 | Semibold, white | Your note on a picture in the library |
| 15 / 20 | Regular, second | The heading on an item |
| 13 / 18 | Regular, white at 82% | The heading on a picture in the library |
| 13 / 18 | Regular, second | The words under a picture on an item, filters, facts, menus |
| 12 / 16 | Regular, third | Labels, percentages, hints. Hex codes in SF Mono. Numbers that change use tabular digits. |

**Long notes on an item.** Over 60 characters the note is set at 17 / 24, so it never becomes a wall. The size is chosen when the item opens and when you leave the field, never while you type.

I drew the same words in Blood in Medium and in Semibold: [the comparison](proof/type-compared.png). In light mode Medium at 15 sits too close to the heading below it. Semibold holds in both themes. macOS spaces SF by itself at every size, so there is nothing to set.

### Space, corners, shadow

- **Space:** 4, 8, 12, 16, 24. Window edge 24. Between pictures 12 both ways. Top bar 52 high.
- **Corners:** keycap and colour swatch 4, chip and strip picture 6, picture and button 8, menu 12, bar 16. Filters, search and round buttons 14, half their height. When one shape sits inside another, the outer corner equals the inner corner plus the gap: chip 6 + gap 10 = bar 16, and row 8 + gap 4 = menu 12.
- **Shadow:** one, for the menus: 16 down, 48 blur, black. It should look like 55% in dark and 18% in light. In Blood that is alpha 0.70 and 0.35. The bar is a window of its own, so it gets the shadow macOS gives every window. Pictures, cards and buttons have none.

### Icons

From [icons.d2studio.dev](https://icons.d2studio.dev/icons?style=bold-duotone), Bold Duotone. Only the filled ones: the first version had `add`, `arrow-left` and `arrow-right-up`, the thinnest of the set, and at 18 pt their two tones looked broken: [before](stills/gallery/icons-before-close.png), [after](stills/gallery/icons-after-close.png).

| Where | Icon |
|---|---|
| Out of the app: on a picture, and Open page | `round-arrow-right-up`, 28 |
| +, back, … | `add-circle`, `round-arrow-left`, `menu-dots-circle`, 28 |
| All | `widget-5`, 16 |
| Websites, Galleries, Apps | `global`, `album`, `smartphone-2`, 16 |
| Components, Motion, Type | `box-minimalistic`, `clapperboard-play`, `text-square`, 16 |
| Brands, Graphics, Tools, Articles | `crown-minimalistic`, `palette-round`, `ruler-pen`, `document-text`, 16 |
| A kind the app does not know | `bookmark`, 16 |
| More filters | `round-alt-arrow-down`, 16 |
| Length of a film, number of pictures | `play`, `gallery-round`, 16 |
| A paused film | `play`, 18 |

- **An icon with a disc is the button.** Its own disc is drawn 28 wide and is what you press, so there is never one shape inside another. The sign on it has the full text colour, or white on a picture.
- **Colour.** Beside a word an icon has the colour of the word. The lighter part is the same colour at half strength, as the set draws it. Icons never use blue.
- **No icon in the search field.** Every magnifier in this style is a filled disc with a short handle. At 18 pt it reads as a ball on a stick, also with a brighter handle: [the comparison](proof/search-icon.png). "Search 3 saves" needs no picture.
- **Not everywhere.** Facts, menu rows and buttons with words have none.
- **Credit.** The set is Solar by 480 Design, under CC BY 4.0, which asks for credit. The wording is in [mock/icons/CREDITS.md](mock/icons/CREDITS.md). It has to ship with the app, and one line belongs in the README.

---

## 4. Every element

### Library

| Element | Why it exists | Values | States |
|---|---|---|---|
| Top bar | One place for everything that is not a picture | 52 high, no line under it. Pictures scroll beneath a 60 pt fade from page to clear | Same always |
| Filter | Narrow by what a save is | A pill, 28 high, with its icon, SF 13. See [Filters](#filters) | Rest: second on the pill surface. Hover: one step stronger. Active: page colour on the text colour, the same weight. Focus: toolkit ring |
| Search | Find by note, heading, tag, site, font or colour | 224 × 28, down to 176 in a narrow window, round ends. Placeholder counts what is in view: "Search 3 saves", or "Search 9 in Articles" | Typing: text level, "2 of 3" at the right end. Esc clears |
| + | For the mouse. The keyboard way is ⌘⇧K | 28 round, disc | Hover: one step stronger. Pressed: 80% opacity |
| Picture | The reason the app exists | Whole, in columns of equal width, the newest on top. Taller than 3 : 4 is cut from the top, wider than 2 : 1 from the middle. See [gallery.md](gallery.md) | Hover: its words, and a film plays. Selected: its words, and a 2 pt candy ring with a 2 pt gap |
| Note and heading | Why you saved it, then what it is | White at the bottom left, over the picture darkened to 92% | Only on the one picture you point at or chose with a key. In over 120 ms, out over 150, with a key at once |
| Maker | Whose it is, before you read anything | 28 round, bottom left, 12 from the edges | Gives way to the words. Nothing if there is no image |
| Arrow | Straight to the page | 28 round, bottom right, black at 60% | Hover: one step darker |
| Mark | What a still cannot show | 28 high, top right, black at 60%: the length of a film, "GIF", or the number of pictures if their maker put several there | At most one |
| Notice | Says why something is missing | One line under the top bar, 28 high, SF 13, second, with one action in text. At most one at a time, and the shortcut being taken comes first | "New saves get no heading, kind or tags. Apple Intelligence is off. Try again" |

**Picture size.** ⌘+ and ⌘− take away or add a column and there is no control on screen. Up to four saves there are 2 columns, up to nine 3, and after that as many as come nearest to 264 wide, until you choose.

### Filters

The words: Websites, Galleries, Apps, Components, Motion, Type, Brands, Graphics, Tools, Articles. Every case is drawn in [filters, dark](stills/filters-dark.png) and [light](stills/filters-light.png).

| Case | What happens |
|---|---|
| Order | All, then the kind you have most of. A tie goes to the kind saved most recently. The order is settled when the window comes to the front, so filters never swap places while you look at them |
| Three saves | All, Tools, Websites. Only kinds you have are shown |
| Fewer than two kinds | No filters. There is nothing to choose between |
| Up to six kinds | All of them |
| Seven or more | The five most used, then **More**, a menu 168 wide with the key beside each. More never holds a single kind |
| Narrow window | As many as fit, the rest in More |
| You pick one from More | It takes More's place as the active filter, so the filter in use is always in sight |
| No kind yet, or it could not be read | In All, always. There is no "Other" filter, because that would name a fault of the app as if it were a kind of thing |
| You save something new | The library goes back to All and clears the search, so you see it arrive |
| Filter and search find nothing | "Nothing in Articles for 'grid'." and **Look in all saves** |

### The words on a picture

| Case | First line | Second line |
|---|---|---|
| Note and heading | Your note: 15 semibold, white | Heading: 13, white at 82% |
| No note | Heading | Up to three tags |
| No heading yet, could not be read, or the picture is a login form or similar | As above | The page's own title. No title: the address without `https://`. A picture: "Image" |
| Waiting, capturing | Your note, or the address | "Waiting its turn" or "Capturing, 34 s". These stand there without a pointer, in the text colours |
| Capture failed | Your note, or the address | Why, and Try again |

- **When something is missing, the library does not say so.** The item page does. A mark on a picture you cannot act on there is only noise.
- **Long text.** Three lines at most: two for the note, or two for the heading if the note has one. Then "…".

### One item

| Element | Why it exists | Values | States |
|---|---|---|---|
| Back, "3 of 3" | Where you are, and the way out | 28 round, disc; third, tabular digits | Hover: one step stronger |
| Open page | The most likely next step | SF 13, second, then the arrow on its disc. Both are one button | Hover: the disc one step stronger, the words in text |
| … | Keeps rare actions off the screen | 28 round, disc | Hover and open: one step stronger |
| Picture | The item | At most 756 wide and never cropped, centred, corner 8. See [Several files](#several-files) for more than one, and for films | |
| Note | Your words lead the column | 22 / 28 semibold. Click or press E to edit in place. The text does not move and no box appears, only the caret | None: the suggestion, or without one "What do you like about it?", regular, third, in the same place. See [The suggested note](#the-suggested-note) |
| Heading | What it is, in a few words | 15 / 20, second, up to 3 lines. Once there is a heading, the page's own title is not shown | None: the page's own title, else the address |
| Kind, From, By, Saved, Tags | Facts you look up. The site is here and not in the library. By is who made it, when the source says so | Label 64 wide, 12, third. Value 13, second. Rows 24 high. Tags are the agent's, then the reading's | No kind: "Choose a kind". No tags: "Add a tag". Both at third, so nothing moves when they arrive. See [Correcting it](#correcting-it) |
| One paragraph | What to take from it | "What your agent saw" if an agent wrote one, else "Worth keeping", unless the same words already stand above as the suggestion or the note. Label 12, third. Text 13, second, up to 6 lines, then "More" | See the next table |
| Colours | Proportion first, then the codes | Strip 36 high, corner 8, widths by share. Codes under it in SF Mono 12. Colours under 1% are left out | Click a code to copy it: it reads "Copied" for 1 s |
| Type | Families and sizes | Rows 22 high, share at the right | |
| Corners | Drawn at real size, because "28" means little until you see it | 32 × 32 corner, 1.5 pt line, number below | |
| Motion | The curve says more than its name does | 32 × 18 curve, what moves, how long | |

The column scrolls by itself, under a 60 pt fade at the bottom. Posts and canvases have no type, corners or motion, so those parts are not there.

### Several files

One picture is on show. The rest wait in a strip at the bottom left: [website](stills/item-dark.png), [post with a film](stills/item-film-dark.png), [its card](stills/item-tall-dark.png), [canvas](stills/item-wide-dark.png), and [every case of the strip](stills/strips-dark.png).

| Question | Answer |
|---|---|
| What is first | The first file, which is the most telling one. In the library it is the only one |
| How you know there is more | The strip. With a single picture there is no strip, and the picture gets its room |
| The strip | Pictures 48 high, as wide as their shape (0.62 to 2.2), 12 apart, corner 6, 24 from the left and from the bottom. It stays where it is while the picture above changes |
| Where you are | A 2 pt ring with a 2 pt gap, in the third text level. Not blue, because blue is for the save you have selected in the library |
| Moving with the mouse | Click one in the strip |
| Moving with a key | ↓ and ↑, next and previous file. ← → and J K stay what they were, the next and previous save |
| Changing picture | At once, no animation. It is centred between the top bar and the strip, so pictures of one shape land in exactly the same place |
| More than fit | The strip slides to keep the one you are on in view, and fades at the end where there are more |
| The words of a picture | One line under it, 13, second, at its left edge, cut with "…". They belong to the picture, so they change with it. Left out when they only repeat the page's title |

**A film and its key frames are one thing in the strip, not five.** The frames show the same film, so together they get the room of one: a strip 240 wide, each frame as wide as the time it stands for, with a thin line where the film is. Click anywhere on it to jump there, drag to look through. So the key frames are the time line, and there is no other control bar. A film without key frames has its one picture as the time line.

| Film | |
|---|---|
| Starting | By itself and silent, from the moment its still was taken. The still you saw in the library starts to move, instead of the film jumping to its first second |
| At the end | Round again, without a gap |
| Under it, at the right | "0:08 / 0:15", 12, third. Then **Unmute**, only if there is sound |
| Pausing | Space, or click the film. A play mark, 44 round, stands in the middle while it is paused |
| Key frames by key | , and . go to the one before and after |
| Another file, another save, the window hidden | It pauses. Sound is off again for the next film |
| Reduce Motion | It waits, paused, with the play mark |

**A GIF** plays by itself and round again, silent, with no time and nothing to press. With Reduce Motion it shows its still.

### The suggested note

Most saves never get a note, and the note is what an agent trusts most. So what the model would keep stands where yours goes, until you write one.

| State | What you see |
|---|---|
| Suggested | The sentence in regular, third. Under it a **tab** key cap and "Keep this, or write your own", 12, third |
| You begin to write | The same, with the caret before it. The first letter replaces it, semibold. Its lines stay free, so nothing below moves |
| Tab | It is kept: regular, text level. While you write, Tab fills it in, so you can change it first |
| You change it | Semibold from the first changed letter, because now you wrote it |
| You ignore it | Nothing is saved |

There is no suggestion when the picture shows a login form or a cookie notice, because then it would be about that. Tab moves between buttons everywhere else, and here again once there is a note.

### Correcting it

The reading is sometimes wrong, so what it says can be changed where it stands. Drawn in [dark](stills/edit-dark.png) and [light](stills/edit-light.png).

| What | How |
|---|---|
| Note | Click it, or E. Return keeps it, Shift-Return makes a new line, Esc puts the old one back |
| Kind | Click it, or C. A menu 168 wide with the ten kinds and "No kind" |
| Tags | Click them, or T. They turn into a line of words with commas between them |

**What you set stays.** Reading or capturing again changes the heading and the paragraph, never a kind or tag you have set. Clicking a tag therefore edits it and does not filter. To see every save with a tag, type it in the search field.

**When the reading is missing** ([dark](stills/details-dark.png), [light](stills/details-light.png)), one sentence stands where the paragraph would be:

| State | Sentence | Action |
|---|---|---|
| Not read yet | "Reading…", third | |
| Could not be read | "This one could not be read.", second | Read again |
| The picture is not the page | The reader's own sentence, such as "The picture shows a login form, not the page behind it.", second | Capture again |

None of these is in the danger colour. Nothing you saved is lost.

### Menu (…, or ⌘K)

232 wide, corner 12, 4 inside, rows 28 high with corner 8. The key for each action is on the right at third. Pause, Unmute and Next picture are only there when there is a film or another picture. Groups are split by 8 pt of space, not a line. **Delete…** asks inside its own row, "Delete this and its files?", and Return confirms. No dialog.

### ⌘⇧K bar

600 × 56, corner 16, centred, its top 22% of the way down the screen. It **never changes height**.

| State | What it shows |
|---|---|
| A link is copied | Chip with the site, then "What do you like about it?", then ↩ Save. The first thing you type is the note |
| Nothing copied | The same line asks "Paste a link" |
| A picture is copied | The picture, 36 × 36, takes the place of the chip |
| Saved before | "Add to your note", then "Saved today", ↩ Add. The library already adds to the old note rather than making a second save |
| Not a link | Your words stay. The right side says "That is not a link", at second. Not red, no shake |

### Unfinished saves

| State | Picture area |
|---|---|
| Waiting | Raised surface, sparse dots |
| Capturing | The dots thicken from the top, one step a second, reaching the end at the 70 s limit |
| Failed | No dots. The reason in a sentence and **Try again** at the bottom left |

The dots are one 4 × 4 ordered pattern of 4 pt squares (3 pt for the popsicle). The lines under them are in [The words on a picture](#the-words-on-a-picture).

### Left out, and why

- **Sidebar.** There is one library and one person. Filters do its job in 28 pt.
- **A "Library" heading.** You can see that it is one.
- **The site in words.** The image of its maker says it at a glance. The address is on the item, and search finds it.
- **A row of tags in the library.** Filters already take that place. Tags are found by search.
- **How many screenshots a page has.** It would be on almost every save, and tells you nothing until you open it. Only pictures their maker put there are counted.
- **Arrows over the picture.** The strip shows where they would lead.
- **Counts on every filter.** Small numbers nobody asked for. The search field says the one that matters.
- **Lifting, scaling or shadows on hover.** The picture is what you are looking at, so it should hold still.
- **More buttons on a picture.** One arrow, always there. Every other action has a key, and the item view has them all.
- **Grey shimmer while loading.** It moves for as long as you wait and tells you nothing.
- **Glass and blur.** Harder to read over busy pages.
- **Settings.** Light and dark follow your Mac.

---

## 5. Motion

**The rule:** if you do it with a key, or many times a day, it does not animate.

| What | Motion |
|---|---|
| Hover on | None, it is there on the first frame |
| Hover off | 150 ms, no bounce |
| Press | 80% opacity at once, back over 150 ms |
| Picture arrives after capture | The dots fade off it over 300 ms, ease-out. Once, the first time only |
| Words on a picture | In over 120 ms, out over 150. With a key at once |
| A film in the library | Plays once the pointer has rested on it for 150 ms, and is the still again when it leaves |
| Opening an item with the mouse | The picture grows from its place in the library over 240 ms, no bounce |
| Closing with the back button | The same, the other way |
| Closing while it still grows | It turns back from where it is, with the mouse or with Esc |
| Menu opened with the mouse | Fades in over 100 ms. Closing is instant |

**Never animates:** the ⌘⇧K bar opening or closing · typing in search and the results it leaves · arrows, J and K · Return, and Esc once the picture is in place · switching filters · changing picture size · moving between the files of a save · the ring moving between saves · a heading taking the place of a title · anything opened by a key, including the item and the menu · the dots thickening (they step once a second) · numbers counting.

**Reduce Motion:** the picture no longer grows, it is simply there. Films and GIFs wait. The fades stay.

---

## 6. Keyboard

You never need the mouse.

| Where | Keys |
|---|---|
| Anywhere on your Mac | ⌘⇧K save |
| Library | arrows move · Return or Space opens · ⌘F or / searches · 0 shows all, 1 to 9 the kinds in order · ⌘V saves the copied link · ⌘+ ⌘− fewer or more columns |
| Library and item | E note · C kind · T tags · O open page · ⌘C copy link · ⇧⌘C copy for Claude · F show files · R capture again · ⌘⌫ delete · ⌘K menu |
| Item | Tab keeps the suggested note · J and K, or → and ←, next and previous save · ↓ and ↑ next and previous file · Esc back |
| Film | Space plays and pauses · M sound · , and . previous and next key frame |
| Bar | Return saves · ⌘Return saves and opens the library · ⌫ on an empty note gives you the link back · Esc closes |

Esc always undoes one step: closes the menu, then clears the search, then the selection. Single letters do nothing while you are typing in a field. If you have all ten kinds, the tenth is reached through More.

---

## 7. Drawing it in Blood

Drawn with Blood 0.0.22 in a throwaway package outside the project, in a window that never appears on screen, then saved as pictures.

| Tested | Result | Picture |
|---|---|---|
| Hover on at once, off over 150 ms | **Works.** Full on the first frame. Going off, the surface passes 28, 21, 18 and is back to the page's 17 at 160 ms | [hover](proof/hover.png) |
| Picture growing into the item | **Works, but not with the toolkit's `View.shared`.** That one clips the picture to where it will end while it is still growing. Our own rectangle, moved by a spring, does it cleanly | [growing](proof/grow.png) |
| Turning back halfway | **Works,** no jump | [turning back](proof/turn-back.png) |
| Opening and closing with a key | **Works,** there on the first frame | [with a key](proof/key-and-close.png) |
| SF in three weights | **Works.** Every width in the mock-ups now matches Blood's | [compared](proof/type-compared.png), [chosen](proof/type-chosen.png) |
| Text that is too long | **The toolkit wraps text but does not add "…".** A short function of ours breaks the lines and adds it | [long text](proof/lines.png) |
| The icons | **Blood cannot draw SVG files, and its icon function only takes SF Symbols, files and emoji.** One small picture holds all shapes and the app colours them. The result is within 5 steps out of 255 of the mock-ups | [icons](proof/icons.png) |
| A film | **Works, in a layer of macOS over our own drawing.** See below | [film](proof/film.png) |
| A GIF that moves | **Works.** 2 to 4 ms for a frame, 8% of one core at 15 frames a second. Blood can read a GIF but keeps its pixels to itself, so macOS (ImageIO) reads it | [GIF](proof/gif.png) |
| The bar's own window | **Works.** Outside the round corners it is fully clear | [bar](proof/bar.png) |
| The caret | **Works.** Exactly `#6FA8F5` and `#1D5FC2` | [bar](proof/bar.png) |
| The fade under the top bar | **Works,** also over a film that is playing. macOS fades that one | [fade](proof/fade.png) |
| Easing curves | **Work,** including one that overshoots and one with steps | [curves](proof/curves.png) |

**The film.** macOS plays the file in a layer of its own over the window (`AVPlayerLayer`), and the app only says where it goes. The layer has round corners and fades out under the top bar. It is in a view without a size, so every click still reaches our own drawing. What lies over a film, such as the words on a card and the menus, is drawn in the toolkit's second layer above it.

Before, AVFoundation handed each frame to Blood, which drew it like any other picture. Everything worked on it with nothing extra, but each frame meant drawing the whole window again. And the toolkit stopped waking the app for every frame of the screen, so most frames were never drawn.

| Measured in the real window, 1120 × 760 at 60 a second | Before | Now |
|---|---|---|
| New pictures a second, two films of 60 | 7 to 15 | 54 to 60 |
| New pictures a second, a film of 25 | 11 to 12 | 25 |
| Work on the app's main thread for each of them, beyond a still library | 2.2 to 3.5 ms | under 0.1 ms |
| Drawings of the whole window, a second | 5 to 18 | 2 |
| The same for a GIF of 20 a second | | 20 new pictures, each 5 to 6 ms to read |

The window was almost completely beside the screen during this. Each drawing of the app reached the display at the first refresh after it was sent, and the film is moved 0.2 ms after that, so the two stay together while you scroll.

**What the build needs to know**

- **Growing picture.** `let p = v.spring("grow$opening", …)` with 0.24 s and no bounce. The picture is drawn in a top layer at a rectangle between its card and its place on the item. The card's rectangle comes from our own column arithmetic, minus the list's scroll. Draw it while `open || p > 0`, or it is missing for one frame. Leave the card's own picture out while its copy is moving. To open at once, count `opening` up: a new spring starts where it should end.
- **Hover.** Read `v.is_hovered(id)`. Give the style `transition: .Snap` while the pointer is on it and a 0.15 s curve when it is not. The resting colour is the hover colour at alpha 0, so only the alpha moves.
- **Edge of a picture.** A box in the line colour with corner 8, and the picture 1 pt inside it with corner 7 and `clip_children`. A border drawn over the picture leaves a pale fringe at the corners.
- **Icons.** [mock/icons/icons.png](mock/icons/icons.png) holds them side by side in cells of 56 × 56 pixels. Red is the full part and green the lighter part. For each theme make two pictures of each icon, in second and in text, with alpha = red + green × light × (1 − red), and send them with `upload_image`. `light` is 0.26 in dark and 0.64 in light, which looks like the set's 50%.
- **Dots.** Also a picture made in memory, replaced once a second while capturing.
- **Film.** `AVQueuePlayer` with `AVPlayerLooper`, shown by an `AVPlayerLayer`. The looper makes its copies of the film a moment later, so add an `AVPlayerItemVideoOutput` without any wishes to each once the player is ready, then seek to `at` and play. The output only tells when the frame that was asked for is there, because `currentTime` jumps to the goal at once. Put the layer where `scene.surface(slot)` says, **right after the toolkit has drawn and not a turn later**. Switch off `preventsDisplaySleepDuringVideoPlayback`, or the Mac never sleeps on an open save.
- **GIF.** Three `IOSurface`s take turns, so the one on show is never the one being drawn. The layer takes them as its `contents`. Frames under 20 ms last 100 ms, as in browsers. Count from when a frame was due and not from when it was drawn, or the GIF runs slow.

**Limits I designed round.** Right-clicks do not reach the app, so there are no right-click menus and … or ⌘K does that job. Shadows can only be black.

**What the app still needs from the library.** A place for the kind and tags you set yourself, which reading and capturing again leave alone.

---

## 8. Decided

These are the direction:

1. The direction, from the screens.
2. SF for all text.
3. Filters by what a save is, not where it came from.
4. The heading with each picture, not the site.
5. Icons from icons.d2studio.dev, Bold Duotone, and of those the filled ones.
6. The library as a gallery like recent.design: pills on top, words only with the pointer or the keyboard, saves that stay put.

These followed on the way, and any of them is easy to change:

- Semibold rather than Medium for your notes.
- With no note, the heading is the first line and tags fill the second.
- Saves without a kind are only in All, with no filter of their own.
- Five filters and More from the seventh kind on.
- One picture at a time with a strip, and a film's key frames as its time line.
- No icon in the search field.
- Clicking a tag edits the tags instead of filtering by it.
