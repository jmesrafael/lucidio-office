# Google Flow prompts: one image per item

For the Level 4 interactive sim (`levels.html`). Save each result in `assets/art/` with the file name shown.

## How to use

1. Upload `assets/reference/office-target.png` as the **style reference** on every prompt.
2. For furniture, also upload a snip of that object from Level 2 of `levels.html` as a **shape reference**
   and add: "keep the same angle and proportions as the shape reference".
3. Copy the item prompt, then paste its style block (A or B) after it.
4. One object per image. Download the PNG (no screenshots).
5. **Do Round 1 first** (3 images). We check the fit before you make the rest.

## Style block A: objects and people (isometric cut-outs)

> Detailed isometric pixel art, true 2:1 isometric angle, camera above looking down, crisp hard pixels, no blur,
> same palette and pixel style as the reference image, warm light coming from the upper left, cozy amber and brown tones.
> One single object only, centered, fully visible, filling most of the frame. Flat solid pure magenta #FF00FF
> background. No floor, no wall, no cast shadow, no glow around the object, no magenta or pink on the object,
> no text, no logos, no watermark.

## Style block B: flat textures (the code tilts these onto the walls and floor)

> Detailed pixel art, crisp hard pixels, no blur, same palette and pixel style as the reference image.
> Perfectly flat straight-on view, NOT isometric, no perspective, no tilt. The subject fills the whole frame edge to edge.
> No text, no letters, no logos, no watermark.

---

## Round 1: fit test

### `desk-trader.png` (1:1) + block A
> A wooden office desk with two beige retro CRT monitors, a beige keyboard, a few papers and a brass desk lamp.
> The long side of the desk runs from the upper-left to the lower-right. The user would sit on the lower-left long side,
> and both monitor screens face the lower-left, clearly visible. Screens are plain flat dark green with nothing on them.
> No chair, no person.

### `chair.png` (1:1) + block A
> An empty black swivel office chair with wheels. The chair faces the upper-right, so we see the back of its backrest
> from behind and slightly from the left.

### `trader1-sit.png` (1:1) + block A
> A young man with short dark hair, rolled-up orange shirt and a headset around his neck, sitting on a black swivel
> office chair, typing with both hands forward. He faces the upper-right, so we see him from behind and slightly
> from the left. Only the man and his chair, no desk, no table, no computer.

---

## Furniture (block A)

### `desk-accountant.png` (1:1)
> Same desk shape, angle and size as the trader desk: one beige CRT monitor with a plain dark green screen, stacks of
> thick ledger books, a calculator with a paper tape, a small iron safe on the floor beside it, a brass desk lamp.
> No chair, no person.

### `desk-it.png` (1:1)
> Same desk shape, angle and size as the trader desk: one beige CRT monitor with a plain dark green screen, a keyboard,
> a laptop, coiled cables, a small network switch, a coffee mug, a brass desk lamp. No chair, no person.

### `desk-spare.png` (1:1)
> Same desk shape, angle and size as the trader desk: one beige CRT monitor switched off with a black screen,
> a keyboard, a brass desk lamp switched off. Otherwise tidy and empty. No chair, no person.

### `bookshelf.png` (3:4)
> A tall narrow wooden bookshelf with four shelves full of colorful books and a few small ornaments.
> Its open front faces the lower-left and one side panel is visible on the right.

### `server-rack.png` (3:4)
> A tall black server rack cabinet with several server units and cables, small status light sockets drawn dark and unlit.
> Its front faces the lower-right and one side panel is visible on the left.

### `plant.png` (3:4)
> A leafy indoor tree in a terracotta pot.

### `coffee.png` (1:1, optional)
> A small wooden cabinet with a retro coffee machine and two mugs on top. Its front faces the lower-left.

---

## Flat textures (block B)

### `floor.png` (1:1)
> Top-down seamless floor texture: exactly 2 by 2 large square tiles in a checkerboard of beige and caramel,
> subtle wear, tileable on all sides.

### `rug.png` (16:9)
> Top-down view of a long dark red office rug with a simple woven border pattern.

### `window.png` (3:4)
> A tall window with a wooden frame and half-open wooden blinds, glowing warm orange sunset light behind it.

### `whiteboard.png` (16:9)
> A wooden-framed whiteboard with a completely blank cream surface and a small marker tray at the bottom.
> Nothing written or drawn on it.

### `wall.png` (1:1, optional)
> Seamless dark navy-purple painted office wall texture, very subtle, tileable on all sides.

### `clock.png` (1:1, optional, magenta background around it)
> A round wooden wall clock with a cream face and hour marks but NO hands and no numbers.

---

## People (block A)

Make the **sitting** image first, then upload it as the character reference for that person's **walk** image.

### Sitting prompt (1:1)
> [CHARACTER] sitting on a black swivel office chair, typing with both hands forward, facing the upper-right,
> seen from behind and slightly from the left. Only the person and the chair, no desk, no computer.

### Walk prompt (16:9)
> The same character as the reference, shown standing without a chair, four full-body figures in one evenly spaced row,
> all the same size with feet on the same line: figure 1 walking toward the lower-right with left foot forward,
> figure 2 walking toward the lower-right with right foot forward, figure 3 walking toward the upper-right (back view)
> with left foot forward, figure 4 walking toward the upper-right (back view) with right foot forward.

| File names | [CHARACTER] |
|---|---|
| `trader1-sit.png`, `trader1-walk.png` | A young man with short dark hair, rolled-up orange shirt, headset around his neck |
| `trader2-sit.png`, `trader2-walk.png` | A woman with black hair in a bun, dark red blouse, glasses |
| `trader3-sit.png`, `trader3-walk.png` | A man with curly brown hair, green sweater vest over a white shirt |
| `acct-sit.png`, `acct-walk.png` | An older man with neat side-parted grey hair, blue shirt, brown tie, round glasses |
| `it-sit.png`, `it-walk.png` | A person with messy ginger hair and a teal hoodie |
| **Total: 10 images** | **5 characters** |

---

## Not needed from Flow

The code draws these on top: light beams, lamp glow, screen text, server lights, dust, speech bubbles,
whiteboard chart, clock hands, day/night tint.
