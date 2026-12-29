# Sprites

**English** | [Português](README.pt-BR.md) | [Español](README.es-ES.md)

The animals of the dynamic wallpapers of Gock, and the converter that turns the sheets ChatGPT draws into the sprite sheets a scene uses.

| Folder | What it has |
|---|---|
| `drawings` | The approved sheets, as ChatGPT drew them, with a magenta background. One folder for each animal |
| `scripts` | The scripts that turn the sheets into the final sprite sheets, and take animals to a scene |
| `animals` | The animals ready for Gock. One folder for each animal: its picture, with all of its poses, and an `animal.json` with how it moves, when it comes and how often |

The folders must stay side by side, with these names: the converter reads `drawings` and writes in `animals`.
The sheets still waiting for approval go in a `new` folder beside them. It is only on your PC: git ignores it.
A sheet that two animals use is in the folder of one of them: `ufo-and-birds` is in `ufo`, and also makes `birds`.

## Why the pictures are so small

In a sheet, each square of the pixel art is 16 to 32 pixels wide, all in one color. A scene is a grid of 640×360 squares, and Gock enlarges
it to fit the screen. So a picture only needs one pixel for each square.

The fox is an example: it is 37 squares wide in its sheet, and 37 pixels wide in its picture. It is the same drawing, with nothing lost.

The smaller animals do lose some detail, as their sheets have more squares than their size in the scene allows. The converter joins several
squares into one.

## How a sheet becomes pictures

1. The sheet is split into squares of the side given in the table, and the color in the middle of each one is taken. Magenta (`#FF00FF`) is
   transparent.
2. The poses are cut apart, by the columns and rows of the table.
3. The poses of a movement go on canvases of the same size, with the body in the same place, for the animal not to shake.
4. The picture is reduced, if the table says so. Each new square takes the color that covers most of it, and the eyes weigh more.
5. The empty edges are cut, and all the poses go in one transparent PNG, with one pixel for each square.

| Animal | Sheet | Side of a square | Poses | Size in the scene, and touches |
|---|---|---|---|---|
| `birds` | `ufo-and-birds`, lower half | 32 | 4×1 | full |
| `ufo` | `ufo-and-birds`, upper half | 32 | 1 | full; its lights go on in turn |
| `fish` | `fish-silver-and-koi`, `fish-trout-and-perch` and `salmon` | 28, 28, 24 | 3×2, 3×2, 3×1 | full |
| `ducks` | `ducks` and `rare-ducks` | 24 | 2×2 | full, and a smaller one for far away; the white duck is the same drawing in other colors |
| `rabbit` | `rabbit` | 20 | 2×2 | full, and a smaller one for far away; the white rabbit is the same drawing in other colors |
| `squirrel` | `squirrel` | 32 | 2×2 | full |
| `adrift` | `bottle-and-boat` | 32 | 2×2 | full |
| `gock` | `gock` | 18 | 3×2 | full; the blink is the sitting pose with a line where each eye was |
| `butterfly` | `butterfly` | 20 | 2×2 | 1 / 2.25, with the feelers and the spots counting more |
| `dragonfly` | `dragonfly` | 32 | 2×2 | full |
| `firefly` | `firefly` | 24 | 2×2 | half; the tail is the same in all the poses, in the color of the small fireflies |
| `frog` | `frog` | 16 | 2×2 | two thirds, with the eye drawn again |
| `otter` | `otter` | 16 | 2×2 | full |
| `turtle` | `turtle` | 16 | 2×2 | three quarters, without the legs, which are under the water; the shell comes up little by little |
| `kingfisher` | `kingfisher` | 16 | 2×2 | half; on its way back it carries the fish of pose 4 |
| `woodpecker` | `woodpecker` | 16 | 2×2 | three quarters; the second pose is the strike, with its head a little back, for only the bill to go into the bark |
| `fox` | `fox`, `fox-standing` and `fox-walking` | 16 | 2×2, and `fox-standing` 2×1 | full, and at 77% for far away; it walks by code |
| `nessie` | `nessie` | 11 | 2×2 | full; it swims, looks around, comes up and dives by code |
| `owl` | `owl` and `owl-perched` | 20 | 2×2 | full; it flaps by code |
| `raccoon` | `raccoon-resting` | 20 | 2×2 | full; it walks by code, from the standing pose |
| `deer` | `deer-resting` | 16 | 2×2 | full; it walks by code, from the standing pose |
| `beaver` | `beaver` | 24 | 2×2 | full |
| `heron` | `heron` | 16 | 2×2 | full; it flaps by code |
| `hummingbird` | `hummingbird` | 32 | 2×2 | full; it flaps by code |
| `bat` | `bat` | 32 | 2×2 | full; it flaps by code |
| `bee` | `bee` and `bee-resting` | 32 | 2×2 | full |
| `crow` | `crow` and `crow-perched` | 32 | 2×2 | full; it flaps by code |
| `goose` | `goose` | 20 | 2×2 | full |
| `loon` | `loon` and `loon-diving` | 24 | 2×2 | full |
| `swan` | `swan` | 16 | 2×2 | full |
| `amazon_parrot` | `amazon-parrot-flying`, `amazon-parrot-perched` and `amazon-parrot-walking` | 16, 20 and 20 | 2×2 | full; it flaps by code |
| `blue_and_yellow_macaw` | `blue-and-yellow-macaw-flying`, `blue-and-yellow-macaw-perched` and `blue-and-yellow-macaw-preening` | 16 | 2×2 | full; it flaps by code |
| `hyacinth_macaw` | `hyacinth-macaw-flying`, `hyacinth-macaw-perched`, `hyacinth-macaw-preening` and `hyacinth-macaw-calling` | 16 | 2×2 | full; it flaps by code |
| `scarlet_macaw` | `scarlet-macaw-flying`, `scarlet-macaw-perched` and `scarlet-macaw-tail-sway` | 16 | 2×2 | full; it flaps by code |
| `toco_toucan` | `toco-toucan-flying`, `toco-toucan-perched` and `toco-toucan-feeding` | 16, 20 and 20 | 2×2 | full; it flaps by code |
| `capybara` | `capybara-walking`, `capybara-resting`, `capybara-swimming` and `capybara-diving` | 24 | 2×2 | full; it walks by code, from the first pose of `capybara-walking` |
| `giant_anteater` | `giant-anteater` | 16 | 1 | full; it walks, forages and licks by code |
| `jaguar` | `jaguar` | 11 | 2×2 | full, and 0.7 for the far ones; it walks by code |
| `maned_wolf` | `maned-wolf` | 11 | 2×2 | full, and 0.7 for the far ones; it walks by code |
| `golden_lion_tamarin` | `golden-lion-tamarin` | 12 | 2×2 | full; it walks by code, from the third pose, and leans as it leaps |
| `sloth` | `sloth-climbing` and `sloth-sleeping` | 24 | 2×2 | full; it hangs, with its hands on the first row |
| `anaconda` | `anaconda-swimming` and `anaconda-diving` | 16 | 2×2 | full, cut at the water line of the first pose of diving; it crawls by code |
| `caiman` | `caiman-swimming`, `caiman-diving` and `caiman-basking` | 16 | 2×2 | full |
| `pink_river_dolphin` | `pink-river-dolphin-surfacing`, `pink-river-dolphin-diving` and `pink-river-dolphin-jumping` | 16 | 2×2 | full |
| `blue_morpho` | `blue-morpho-flying` and `blue-morpho-resting` | 32 | 2×2 | full |
| `snowshoe_hare` | `snowshoe-hare` | 16 | 2×2 | full |
| `ermine` | `ermine` | 32 | 2×2 | full |
| `cardinal` | `cardinal` and `cardinal-perched` | 32 | 2×1, 2×2 | full; it flaps by code |
| `snowy_owl` | `snowy-owl` and `snowy-owl-perched` | 16 | 2×1, 2×2 | full; it flaps by code |
| `moose` | `moose` | 16 | 1 | full; it walks, blinks and lowers its head by code |
| `wolf` | `wolf` | 12 | 2×2 | full; it walks and blinks by code |
| `bear` | `bear` | 12 | 2×2 | full; it walks and blinks by code |
| `polar_bear` | `polar-bear` | 12 | 2×2 | full; it walks and blinks by code |
| `dog` | `dog` | 16 | 2×2 | full; it walks, blinks and breathes by code |
| `cat` | `cat` | 24 | 2×2 | full; it walks and breathes by code, and the orange one is the gray one in other colors |
| `penguin` | `penguin`, `penguin-sliding` | 16 | 2×2 | full; its feet and its blink are made by code |

## The picture of an animal

`animals/crow/crow.png` has all the poses of the crow: a row for each movement, from left to right. The poses of a row have the same size, and
there is an empty pixel between two of them, and between two rows. `sheet`, in `animal.json`, says how to cut it, from the top row down, and
`convert.py` writes it by itself:

```json
"sheet": [
  {
    "name": "near",
    "size": [18, 14],
    "poses": 6
  },
  {
    "name": "perched",
    "size": [16, 12],
    "poses": 4
  }
]
```

The poses are called `near-1`, `near-2` and so on, and those are the names that `drawings`, in `animal.json`, uses.

## Walks made by code

The fox, the jaguar, the maned wolf, the giant anteater, the capybara, the deer, the raccoon, the golden lion tamarin, the moose,
the wolf, the dog and the cat have one drawing for their walk. `walk.py` makes the 12 poses of it: the legs go back on the ground and fold in the air, the body goes up and down by one
square, and the tail sways. Squares only move, so nothing gets blurred, and the body is the same in all of the poses. A square
never sticks out alone from a leg or from the tail, and the tiny holes between two crossing legs are closed. What you mark as a near leg must
not have squares of the far one: they would walk along with it.

The version for far away is the same drawing, reduced once and then made to walk. The poses would tremble if each were reduced on its own.

What it needs to know about a drawing is in `walks.json`, in squares from the top left corner:

| Field | What it says |
|---|---|
| `gait` | `walk` for the slow ones, `trot` for the light ones |
| `legs` | The four legs. `near` are the ones in front of the body, `far` the ones behind it |
| `cut` | Where a leg is: `[row, from, to]`, from that row down until the next one |
| `like` | A leg that is a copy of another, for when the drawing hides it; `tones` makes it darker |
| `hip`, `joint`, `lean` | The column it hangs from, how many rows into the body, and how far ahead its foot stands |
| `wide` | How wide the hind and the front legs are at least, from the thigh to over the foot; for drawings with thin legs |
| `foot` | How many squares wider than the leg its foot is: 1, if it does not say |
| `clear` | What is erased under the body, for the legs of the drawing to go: `[row, from, to]` |
| `tail` | Where it starts (`root`, and `from` which row), and how much it sways |

`convert.py` prints the `stride` for `animal.json`, for the feet not to slide. A `speed` near 6 times the `stride` is about one cycle a second.

A drawing works when its four legs are apart from each other, straight, and the tail does not touch them. To ask for one:

```text
Open [FULL PATH OF AN APPROVED SHEET, such as C:\...\drawings\jaguar\jaguar.png] and use it only as a reference for the style. Draw a [ANIMAL], one pose only, standing still, seen from the side and facing right.

LEGS: all four on the ground, straight and apart from each other, with the background showing between them. Strong thighs, and shins at least 3 squares wide. The two behind the body are darker.
TAIL: raised, touching neither the legs nor the ground.
SIZE: about [WIDTH]×[HEIGHT] squares. At most 14 colors.
STYLE: 16-bit pixel art. Big sharp squares of exactly [SIDE]×[SIDE] px, all on the same grid, each of a single color. No outline, gradient, soft edge, glow or transparency.
IMAGE: 1536×1024, landscape, with a flat pure magenta background, #FF00FF. No ground, grass, shadow or text.

Save it as [FULL PATH, such as C:\...\new\puma.png].
```

### Bears and penguins

`prowl.py` makes the 32 poses of the walk of the two bears. Their legs have joints, and are painted in each pose with the colors that the recipe
gives; the rest is the drawing. The times are of a real brown bear on video: a front foot lands just after the hind one of the same side, and
the hips, the shoulders and the head go down each in its time. The body goes one square ahead in each pose, so `stride` is 2, and a `speed`
of 21 is the pace of the real one.

The penguin has two legs. Its recipe takes the body from the three drawings of its sheet, and makes the feet by code.

## Flaps made by code

The macaws, the parrot, the toucan, the owls, the heron, the crow, the cardinal, the hummingbird and the bat have two drawings to fly: with
their wings up and with their wings down. `wing.py` makes the poses between them: the body stays still, and a wing only gets shorter or longer from the
shoulder on. To make it shorter it leaves the same rows of the whole wing out, so nothing blurs and a stripe stays a stripe.

In a recipe, `flaps('owl')` makes 8 poses out of the sheet `owl`, and `flaps('crow', 6)` makes 6, which are enough for the small ones. The
number is always even, for no pose to show the wing right from the side, where it is a flat block. It reads the first and the last pose of
the sheet. The others only help to tell the wing from the body, and a new sheet does not need them: ask for the two alone, side by side, and
use `rows=1`.

If the wing has the color of the body, as the one of the scarlet macaw has, `like` names the sheet of another bird with the same shape, that
shows where it is.

In `animal.json`, `going` has the poses there and back: 1, 2… 8, 7… 2. With more poses, raise `beat`, or lower `stride`, for the bird not to
flap slower.

The butterfly, the blue morpho, the dragonfly, the bee, the firefly and the kingfisher use the drawings of their sheets as they are. What a
bird does while perched comes from drawings too.

To ask for the two poses:

```text
Open [FULL PATH OF AN APPROVED SHEET, such as C:\...\drawings\toco_toucan\toco-toucan-flying.png] and use it only as a style reference. Draw a [BIRD] flying, from the side and facing right, in two poses, side by side.

- Left: both wings up.
- Right: both wings down.
Only the wings change. The head, the body and the tail are identical in both, square by square, and are at the same place of each half.
WINGS: joined to the same point of the back, swept backward, the one behind the body darker and showing ahead of the other.
SIZE: about [WIDTH]×[HEIGHT] squares in each pose. At most 12 colors.
STYLE: 16-bit pixel art. Large, crisp squares of exactly [SIDE]×[SIDE] px, all on the same grid, each of a single color. No outline, gradient, soft edge, glow or transparency.
IMAGE: 1536×1024, landscape, with the whole background in plain pure magenta, #FF00FF. No sky, cloud, shadow or text.

Save it at [FULL PATH, such as C:\...\new\hawk.png].
```

## A snake that crawls by code

`slither.py` makes the 18 poses of the anaconda ashore out of its swimming sheet. It takes the waves out of the body, which gives the colors of
each column, and puts them back one square further in each pose. The head is the same in all of them, and the tail ends in a tip.

In `animal.json`, `stride` is 2, as two poses go by in each stride: the bends stay where they are on the ground, and the body goes along them.

## A monster that swims by code

`monster.py` moves Nessie out of four drawings: with the neck low, with the neck up, looking back, and the tail with the arch of the back. The
humps roll one after the other, the neck comes out of the water little by little, and in the dive the back goes by, and then the tail. The parts
are apart in the sheet, with empty columns between them, and all of them end at the line of the water.

## Running the converter

It needs Python 3.9 or newer, and Pillow (`pip install pillow`). In the `scripts` folder:

- `python convert.py` makes the pictures of every animal.
- `python convert.py fox frog` makes only these.
- `python convert.py --new` makes those of the sheets in `new`, and leaves `animals` as it is.
- `python convert.py --to FOLDER` writes in another folder, and leaves `animals` as it is.

To change the size of an animal, change `half`, `fewer` or `scaled` in its recipe, in `convert.py`.

## Editing a drawing by hand

- **In the sheet:** paint whole squares, of the side given in the table, with a pencil and no smoothing, as only the middle of each square is
  read. Then run `convert.py` and `install.py`.
- **In the picture:** one pixel is one square of the scene, and all the poses are side by side. This is the best way for the reduced animals,
  but running `convert.py` for the same animal erases the edit. Do not move a pose nor paint the empty pixel between two of them: what is out
  of its place is cut. To make a pose larger, change its `size` too.

## Visual style

Every animal must look as if the same person drew it. The approved sheets share these rules:

| What | Rule |
|---|---|
| Sheet | 1536×1024, plain `#FF00FF` background, and no magenta in the animal |
| Squares | All of the same size and on the same grid, each in one flat color |
| Colors | 5 to 16 for each animal: two or three shades for each part of the body |
| Light | Soft, from above, with the darker shades under the body |
| Edges | No black outline, gradient, blur, glow or transparency |
| Direction | Side view, facing right; Gock mirrors it when it goes left |
| Poses | The same animal in all of them: size, colors and body do not change, only the parts that move |
| Around it | Nothing: no ground, water, shadow, text, frame or grid lines |

Swimming animals end in a straight line where the water is, with no feet. Flying ones keep the body still, and only the wings change.

**Size.** Ask for the animal with the number of squares it will have in the scene. A sheet with more squares has to be reduced, and small
animals become a blur. Compare with the ones that are ready, in squares:

| Animal | Size | Animal | Size |
|---|---|---|---|
| Firefly | 7×7 | Rabbit, sitting | 20×23 |
| Butterfly | 9×7 | Duck | 25×16 |
| Frog, sitting | 14×10 | Turtle | 29×8 |
| Squirrel, sitting | 15×11 | Fox | 37×21 |
| Bee | 6×5 | Deer | 38×25 |

Then choose the side of the square, for a sheet with 2×2 poses:

| Animal of up to | Side |
|---|---|
| 20×13 squares | 32 |
| 28×18 squares | 24 |
| 34×23 squares | 20 |
| 42×28 squares | 16 |

### Prompt

Give the full path of an approved sheet of a similar animal, such as `drawings/fox/fox.png`, and replace what is in brackets.

```text
Open [FULL PATH OF THE APPROVED SHEET] and use it only as a reference for the style: same kind of squares, shading and level of detail. Draw a [ANIMAL].

POSES (2 columns and 2 rows, all facing right, the same animal in the four, with the same size and the same colors)
- Top left: [POSE 1]
- Top right: [POSE 2]
- Bottom left: [POSE 3]
- Bottom right: [POSE 4]
Only the parts that move change. The rest of the body is identical, square by square.

SIZE: about [WIDTH]×[HEIGHT] squares in each pose.

COLORS: [COLORS, such as: red coat #ed3f26, shade #bc171d, chest #fddfbc, dark legs #75111e]. At most 12 colors in all.

STYLE: 16-bit pixel art. Large, sharp squares of exactly [SIDE]×[SIDE] px, all of the same size and on the same grid, each in one flat color. Soft light from above, darker under the body. No black outline, gradient, smooth edges, glow or transparency.

IMAGE: 1536×1024, landscape. Plain pure magenta background, #FF00FF, and no magenta in the animal. Each pose whole and apart from the others.

DO NOT INCLUDE: ground, grass, water, shadow on the ground, text, frame, grid lines.
```

### Before approving

- The squares are exact. If they are not, the converter picks wrong colors.
- The body is the same in all the poses. If it is not, the animal shakes as it moves.
- It has the right size beside the others in the scene.

If one of these fails, ask for the sheet again, saying what is wrong, instead of fixing it in the recipe.

## Approving a new sheet

1. Save the sheet in `new`. To redraw an animal, give it the name of its sheet of today, such as `fox.png`.
2. Run `python convert.py --new`. The pictures go to `new/preview`, which is made again each time. If an animal uses two sheets and only one
   is in `new`, the other comes from `drawings`.
3. If they are good, move the sheet to the folder of the animal in `drawings`, in the place of the old one, and run `python convert.py fox` to update `animals`.

A redrawn animal keeps its recipe only if the side of the squares and the poses are the same.

## Adding an animal

1. Save its sheet, made in the visual style above, in `new`.
2. Add the side of its squares to `SIZE`, in `tools.py`.
3. Write its recipe in `convert.py`, and add it to the `RECIPES` list. If it walks on four legs, one drawing is enough: see "Walks made by code". If it flies, two are: see "Flaps made by code".
4. Approve the sheet, as above.
5. `convert.py` starts its `animal.json`, in its folder in `animals`, with the `sheet`. Write the rest, starting from the one of a similar animal.

## How Gock gets the animals

In Preferences → Wallpapers → Dynamic, **Update animals** reads `animals` from the `main` branch of this repository. It downloads
only the animals that changed since the last time, and leaves the scene as it is if any of them is wrong.

`scenes`, in `animal.json`, has the folders of the scenes that take the animal, such as `"scenes": ["whispering-lake"]`.

To try the animals before publishing them, set `GOCK_SPRITES_DIR` to the full path of your clone and open Gock again. It then reads
from there.

## Taking animals to a scene

In the `scripts` folder, `python install.py SCENE-FOLDER fox frog` copies the picture of each and adds them to the `animals.json` of the scene.
An animal the scene already has is replaced.

Then, in that `animals.json`, redo `places`: the paths and areas were drawn for Whispering Lake, and each landscape has its own. Check
`weathers` and `chance` too.

`chance` is in %, by season and time of day. What is left out is 0, and a single number is for all of the season, or of the year:

```json
"chance": {
  "spring": {
    "sunrise": 45,
    "sunset": 40
  },
  "summer": 20
}
```

`kinds` has the varieties of an animal, such as the white duck: each one has its own `chance` and poses, `flock` for how many at once,
and `needs` for one that only comes with another, such as the ducklings with a duck. One of them has no `chance`, and takes what is left.

The same animal can move in more than one way. `moves` is how it goes in all of its places, and a place may have its own, with the
pictures that match it. This one walks ashore and swims in the lake:

```json
"moves": "visit",
"speed": 11,
"places": [
  {
    "name": "right bank",
    "drawing": "near",
    "path": [[674, 351], [545, 349]]
  },
  {
    "name": "open water",
    "drawing": "swimming",
    "moves": "dive",
    "speed": 7,
    "stay": [50, 110]
  }
]
```

Leave a drawing without a place, and its pictures are never shown. The movements are `fly`, `swim`, `drift`, `jump`, `visit`, `flit`,
`dive`, `plunge` and `slide`. A place that has `moves` starts over: besides `speed` and `flock`, it takes nothing from the animal.

`slide` is for the frozen lake, as the penguin: it walks in, throws itself on its belly, slides, gets up and stays for a while (`pauses`). It
only comes in the seasons that the `manifest.gockscene` of the scene lists in `frozen`. Its drawing may have `diving` for when it throws itself
down, `sliding`, whose last pose is of when it pushes itself, and `rising` for when it gets up.

Those of the water (`swim`, `drift`, `jump`, `dive`, `plunge` and `slide`) take no `path`: they are all over the lake, and go another way each time. Give the
place a `shape` to keep them to a part of it. The farther they are, the smaller Gock paints them, so one drawing is enough: make it for the
middle of the lake. A swimmer turns back at the shore until it finds a way out; what drifts sinks there.

The ways out are the sides of the picture that the water reaches. Where it goes on behind something, as a trunk, say so in the
`manifest.gockscene` of the scene, inside `map`, with a line that nobody sees:

```json
"openings": [
  {
    "name": "behind the near tree",
    "from": [20, 231],
    "to": [20, 262]
  }
]
```

One that visits the bank may leave by the water, as the frog: give that place a `leap`, the point of the water it jumps to, as
`"leap": [176, 305]`. Without it, it goes back by its path.

If an animal looks too large or too small there, give that place a `scale`, from 0.67 to 1.5:

```json
"places": [
  {
    "name": "far shore",
    "drawing": "near",
    "scale": 0.75,
    "path": [[-20, 180], [90, 176]]
  }
]
```

Gock paints the same picture with smaller or larger squares, and its speed follows. There is no need to convert the sheet again. The
squares are rounded to whole pixels of each monitor, so 0.75 comes out as 67% on Full HD and 75% on 2560×1440. For a size out of that
range, ask for a new sheet.

Nessie (`nessie`) belongs only to the Loch Ness pack.
