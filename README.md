# Sprites

**English** | [Português](README.pt-BR.md) | [Español](README.es-ES.md)

The animals of the dynamic wallpapers of Gock, and the converter that turns the sheets ChatGPT draws into the sprite sheets a scene uses.

| Folder | What it has |
|---|---|
| `drawings` | The approved sheets, as ChatGPT drew them, with a magenta background. One folder for each animal |
| `scripts` | The scripts that turn the sheets into the final sprite sheets, and take animals to a scene |
| `animals` | The animals ready for Gock. One folder for each animal: its picture, with all of its poses, and an `animal.json` with how it moves, when it comes and how often |
| `decor` | What a scene puts up for a feast, as Halloween and Christmas: `decor.png`, which `decor.py` draws by code, and a `feasts.json` for each scene. Copy both to the folder of the scene |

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
| `fish` | `fish-silver-and-koi`, `fish-trout-and-perch` and `salmon` | 28, 28, 24 | 3×2, 3×2, 3×1 | full; each leaps by code (`arching`, in `leap.py`), from its second pose |
| `ducks` | `ducks` and `rare-ducks` | 24 | 2×2 | full, and a smaller one for far away; the white duck is the same drawing in other colors |
| `rabbit` | `rabbit` | 20 | 2×2 | full, and a smaller one for far away; the white rabbit is the same drawing in other colors |
| `squirrel` | `squirrel` | 32 | 2×2 | full |
| `rat` | `rat` | 12 | 4×5 | full; `rodent.py` draws the sheet by code; it runs, sniffs, stands up and washes its face |
| `adrift` | `bottle-and-boat` | 32 | 2×2 | full |
| `canoe` | none: `boat.py` draws it by code | | 24 | full; a whole stroke of the paddle |
| `balloons` | none: `balloon.py` draws them by code | | 16 | full; four balloons, each with its flame out and in three poses of it |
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
| `pink_river_dolphin` | `pink-river-dolphin-surfacing`, `pink-river-dolphin-diving` and `pink-river-dolphin-jumping` | 16 | 2×2 | full; it leaps by code (`arching`, in `leap.py`), from the third pose |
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
| `horse` | `horse` | 8 | 2×2 | full; it walks, blinks and bends its neck by code, and the black and the white are the brown one in other colors |
| `cow` | `cow` | 8 | 2×2 | full; it walks, blinks and bends its neck by code |
| `sheep` | `sheep` | 16 | 2×2 | full; it walks and blinks by code |
| `pig` | `pig` | 16 | 2×2 | full; it walks and blinks by code |
| `wild_boar` | `wild-boar` | 16 | 2×2 | full; it walks and blinks by code |
| `chickens` | `hen`, `rooster-and-chicks` | 24, 20 | 2×2 | full; the hen, the rooster and the chick walk by code, and the hen blinks |
| `tiger` | `tiger` | 8 | 2×2 | full; it walks and blinks by code, and the white one is the orange one in other colors |
| `lion` | `lion` | 8 | 2×2 | full; it walks and blinks by code |
| `lioness` | `lioness` | 8 | 2×2 | full; it walks and blinks by code |
| `elephant` | `elephant` | 8 | 2×2 | full; it walks and blinks by code |
| `rhinoceros` | `rhinoceros` | 8 | 2×2 | full; it walks, blinks and bends its neck by code |
| `hippopotamus` | `hippopotamus` | 8 | 2×2 | full; it walks, blinks and bends its neck by code |
| `giraffe` | `giraffe` | 8 | 3×1 | full; it walks, blinks and bends its neck by code |
| `zebra` | `zebra` | 8 | 2×2 | full; it walks, blinks and bends its neck by code |
| `ostrich` | `ostrich` | 8 | 2×2 | full; it walks, blinks and bends its neck by code |
| `flamingo` | `flamingo` | 12 | 2×2 | full; it walks, blinks and bends its neck by code |
| `capuchin_monkey` | `capuchin-monkey` | 16 | 2×2 | full; it walks and blinks by code |
| `chimpanzee` | `chimpanzee` | 8 | 2×2 | full; it walks and blinks by code |
| `gorilla` | `gorilla` | 8 | 2×2 | full; it walks and blinks by code |
| `orangutan` | `orangutan` | 8 | 2×2 | full; it walks and blinks by code |
| `meerkat` | `meerkat` | 20 | 2×2 | full; it walks and blinks by code |
| `kangaroo` | `kangaroo` | 8 | 2×2 | full; it hops and blinks by code |
| `koala` | `koala` | 20 | 2×2 | full; it walks and blinks by code |
| `panda` | `panda` | 12 | 2×2 | full; it walks as the bears, by code |
| `goat` | `goat` | 12 | 2×2 | full; it walks and blinks by code, and its other poses are those of the sheet |
| `billy_goat` | `billy-goat` | 12 | 2×2 | full; it walks and blinks by code, and its other poses are those of the sheet |
| `donkey` | `donkey` | 8 | 2×2 | full; it walks and blinks by code, and its other poses are those of the sheet |
| `camel` | `camel` | 8 | 2×2 | full; it walks and blinks by code, the two legs of a side together, and its other poses are those of the sheet |
| `dromedary` | `dromedary` | 8 | 2×2 | full; it walks and blinks by code, the two legs of a side together, and its other poses are those of the sheet |
| `leopard` | `leopard` | 8 | 2×2 | full; it walks and blinks by code, and its other poses are those of the sheet |
| `cheetah` | `cheetah` | 8 | 2×2 | full; it walks and blinks by code, and its other poses are those of the sheet |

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
| `gait` | `walk` for the slow ones, `trot` for the light ones, `pace` for those that move both legs of a side almost together. For two legs, see below |
| `legs` | The four legs. `near` are the ones in front of the body, `far` the ones behind it |
| `cut` | Where a leg is: `[row, from, to]`, from that row down until the next one |
| `like` | A leg that is a copy of another, for when the drawing hides it; `tones` makes it darker |
| `hip`, `joint`, `lean` | The column it hangs from, how many rows into the body, and how far ahead its foot stands |
| `wide` | How wide the hind and the front legs are at least, from the thigh to over the foot; for drawings with thin legs |
| `foot` | How many squares wider than the leg its foot is: 1, if it does not say |
| `clear` | What is erased under the body, for the legs of the drawing to go: `[row, from, to]` |
| `tail` | Where it starts (`root`, and `from` which row), and how much it sways |
| `poses` | How many there are in a cycle: 12, if it does not say. |
| `reach`, `folds` | How long its step is and how much a leg folds in the air, against those of its gait: 0.7 and 0.5 for a koala |

`convert.py` prints the `stride` for `animal.json`, for the feet not to slide. With 12 poses, a `speed` near 6 times the `stride` is about one cycle a second.

A drawing works when its four legs are apart from each other, straight, and the tail does not touch them. To ask for one:

```text
Open [FULL PATH OF AN APPROVED SHEET, such as C:\...\drawings\jaguar\jaguar.png] and use it only as a reference for the style. Draw a [ANIMAL], one pose only, standing still, seen from the side and facing right.

LEGS: all four on the ground, straight and apart from each other, with the background showing between them. Strong thighs, and shins at least 3 squares wide. The two behind the body are darker.
TAIL: raised, touching neither the legs nor the ground.
SIZE: about [WIDTH]×[HEIGHT] squares. At most 48 colors.
STYLE: 32-bit pixel art, with up to six shades for each part of the body, in rounded clumps of three or more squares. Big sharp squares of exactly [SIDE]×[SIDE] px, all on the same grid, each of a single color. No outline, gradient, soft edge, glow or transparency.
IMAGE: 1536×1024, landscape, with a flat pure magenta background, #FF00FF. No ground, grass, shadow or text.

Save it as [FULL PATH, such as C:\...\new\puma.png].
```

### Large animals and apes

A large leg that leans gets a long foot and a thin ankle. So `puppet.py` makes the walk of the elephant, the hippopotamus, the giraffe, the monkeys and the panda: it cuts each leg of the drawing into bones, and each bone turns
whole around its joint. A leg is as thick in the air as on the ground, with the marks of the drawing. `cycle` in `walks.json` chooses it:

| Field | What it says |
|---|---|
| `cycle`, `go` | How many squares it goes in a cycle, and how many in a pose: 1, if it does not say, so the poses are as many as the squares |
| `joints` | Of each leg: `[column, row]` of the hip, the knee, the hock or the wrist, and the ankle. An ape's hind leg has no hock |
| `thick` | Of each leg: how far it goes to each side at each joint |
| `cut`, `within` | Of each leg: `[row, from, to]`, where it is under the body, and the most it may take inside the body |
| `hold`, `rump` | Of a near leg: the body stays as it is down to the row `hold`, and what is behind the column `rump` goes with the leg |
| `far`, `side` | How far ahead of the near hips the far ones are; `side` is for one leg |
| `down` | For how much of a cycle a foot is on the ground |
| `moves` | Of the hind and of the front legs: `lift`, how high the foot goes; `rolls`, how much the heel goes up before it leaves the ground, and from when; `hangs`, how much the foot folds in the air |
| `broad`, `dim` | Legs wider than in the drawing, and far ones darker than in it |
| `hangs` | `true` when the tail hangs beside the hind leg |
| `soft` | From which row down a loose square, or one that sticks out of a leg, goes away |
| `flows` | The body goes with the near thigh and shoulder, more the closer it is to them: the column where the thigh ends, those of the shoulder, from and to, and the one from which nothing moves |

`clear` and `tail` are the same as above.

### Those whose thigh and shoulder go along

With stripes, or a thigh and a shoulder that show, a leg that turns alone looks loose from the body. So `stride.py` cuts nothing and paints
nothing: each row of the drawing slides, the thigh and the shoulder go with the leg, and the flank between them stretches. The steps are
those of `puppet.py`, or of a horse with `"gait": "hoof"`. `slide` in `walks.json` chooses it. So walk the
big cats, the zebra, the giant anteater, the golden lion tamarin, the wolf, the dog, the moose, the deer, the wild boar, the rhinoceros, the
goats, the donkey and the camels:

| Field | What it says |
|---|---|
| `slide` | `hind`: the row where the thigh starts to move, and its columns, from and to. `front`: the same for the shoulder, and the column from which nothing moves. `rump`: the row down to which the rump stays with the tail. `most`: how many squares the thigh and the shoulder go back and ahead. `whole`: the legs, `hind` or `front`, whose bone under the body never stretches |
| `side`, `tones` | In a far leg, how many squares it is ahead of the near one, in the place of `far`; and its colors, as in `walk.py` |
| `paw` | The row where the foot starts: from there down it is one piece |
| `hold` | Of a near leg: the row where it leaves the body |
| `shade` | Of a far leg: the row down to which the shadow of the body is on it |
| `ahead` | How far ahead of the hip the `hind` and the `front` feet land, for them not to touch |

`joints`, `cut`, `cycle`, `far`, `down`, `moves`, `clear` and `tail` are the same as above.

### Bears and penguins

The two bears walk with `puppet.py` too, with `"gait": "prowl"`. The times are of a real brown bear on video: a front foot lands just after the
hind one of the same side. The body goes one square ahead in each of the 32 poses, so `stride` is 2, and a `speed` of 21 is the pace of the
real one.

The penguin has two legs. Its recipe takes the body from the three drawings of its sheet, and makes the feet by code.

### Animals with hooves

`hoof.py` does the same for a horse, a cow and others like them, with `"gait": "hoof"` in `walks.json`. The joints come from the photographs of a
walking horse and a walking ox by Muybridge, from 1887.

| Field | What it says |
|---|---|
| `like` | whose steps it takes: `horse`, or `cow` |
| `rump`, `elbow`, `under` | the columns of the rump and of the elbow, and the row where the belly ends |
| `hip`, `stifle`, `shoulder` | where the thigh starts, how far the stifle is from it, and where the front leg goes into the body |
| `wide` | how wide each leg is, from its top to the hoof |
| `straight` | 1 for a hind leg like a column, as a cow has; without it, the hock shows |
| `clear`, `paint` | the legs of the drawing to take away, and the belly to paint in their place |
| `inks`, `shades` | the colors of the legs, and their shades from the back to the front of each leg |
| `toe` | how long the hoof is in the air: 2, if it does not say |

### Birds that walk, and kangaroos

These need one drawing too, where they stand on both legs. The legs have joints and are painted in each pose, and the rest is the drawing. The
recipe is the same `walking(...)`, and `walks.json` has these fields, in squares:

| Field | What it says |
|---|---|
| `gait` | `strut` for a bird, `bound` for a kangaroo |
| `hip` | Where the legs come out of the body: `[column, row]` |
| `clear` | What is erased under the body, for the legs of the drawing to go: `[row, from, to]` |
| `inks` | The colors. A bird has `leg`, `far` and, if they are others, `thigh`, `foot`, `far thigh` and `far foot`. |
| `shades` | The shades of the `near` leg and of the `far` one, from the back to the front. A kangaroo also has those of the `near foot` and of the `far foot`, and `claw`, the color of its toes |
| `wide`, `toes`, `neck` | Of a bird: how wide the leg is at the top, the ankle and the foot; the toes ahead and behind; and `from`, `base`, `head` and `nods`, for the head to stay behind and catch up |
| `bobs` | Of a bird: 0 for one with short legs, for its body to stay level |
| `bends`, `sole` | Of a bird: how bent its legs are, 1.03 if it does not say and 1.01 for long ones; and how many rows its foot has |
| `tail`, `foot`, `round`, `high` | Of a kangaroo: the column where the tail ends and the body starts, how long the foot is, how thick the leg is, and how high it hops |
| `rise`, `land`, `ahead` | Of a kangaroo: how many squares higher its hip is when it leaves the ground and when it lands, for the leg to stretch, and how far ahead of the hip its foot stands |
| `sole`, `trail`, `fold` | Of a kangaroo: how thick its foot is at the heel, where the toes bend and at the tip; how far it turns behind in the air, in degrees, and until which part of the flight; and where the heel goes as the leg folds, in lengths of the leg |
| `over` | Of a kangaroo: over this row the leg does not cover the marks of the drawing |
| `poses` | How many there are in a cycle: 12 for a bird and 16 for a kangaroo, if it does not say. 6 are enough for a chick |

The stride of a kangaroo is a whole hop. Give it `pauses` in `animal.json`, as `[0.05, 0.4]`, for it to stop only on the ground.

### One drawing in other colors

`dyed(poses, {'#7a4a2b': '#2b272c'})` gives the same poses with some colors changed, as the orange cat out of the gray one. Ask for a sheet
where each part, as the fur and the mane, has colors of its own.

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
SIZE: about [WIDTH]×[HEIGHT] squares in each pose. At most 48 colors.
STYLE: 32-bit pixel art, with up to six shades for each part of the body, in rounded clumps of three or more squares. Large, crisp squares of exactly [SIDE]×[SIDE] px, all on the same grid, each of a single color. No outline, gradient, soft edge, glow or transparency.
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
| Colors | 32-bit: up to 48 for each animal and up to six shades for each part of the body, in rounded clumps of three or more squares. The older animals have 5 to 16 |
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
| 60×38 squares | 12 |
| 92×60 squares | 8 |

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

COLORS: [COLORS, such as: red coat #ed3f26, shade #bc171d, chest #fddfbc, dark legs #75111e]. At most 48 colors in all.

STYLE: 32-bit pixel art, with up to six shades for each part of the body, in rounded clumps of three or more squares. Large, sharp squares of exactly [SIDE]×[SIDE] px, all of the same size and on the same grid, each in one flat color. Soft light from above, darker under the body. No black outline, gradient, smooth edges, glow or transparency.

IMAGE: 1536×1024, landscape. Plain pure magenta background, #FF00FF, and no magenta in the animal. Each pose whole and apart from the others.

DO NOT INCLUDE: ground, grass, water, shadow on the ground, text, frame, grid lines.
```

### Before approving

- The squares are exact. If they are not, the converter picks wrong colors.
- The body is the same in all the poses. If it is not, the animal shakes as it moves.
- It has the right size beside the others in the scene.

Part of this can be checked by a program, that says `OK` or what is wrong: `python check.py ../new/horse.png 8 2x2 64x48`, with the side of the
squares, the columns and rows of poses, and the most squares a pose may have.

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

`scenes`, in `animal.json`, has the folders of the scenes that take the animal, such as `"scenes": ["whispering-lake"]`. An animal with an empty list is ready, and waits for its scene: it goes nowhere.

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
and `needs` for one that only comes with another, such as the ducklings with a duck: they go in a line after it, on the water or ashore. One of them has no `chance`, and takes what is left.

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
`dive`, `plunge`, `slide`, `row` and `float`. A place that has `moves` starts over: besides `speed` and `flock`, it takes nothing from the animal.

`slide` is for the frozen lake, as the penguin: it walks in, throws itself on its belly, slides, gets up and stays for a while (`pauses`). It
only comes in the seasons that the `manifest.gockscene` of the scene lists in `frozen`. Its drawing may have `diving` for when it throws itself
down, `sliding`, whose last pose is of when it pushes itself, and `rising` for when it gets up.

`row` is for a boat with somebody in it, as the canoe: it crosses the lake from one side to the other, and rests now and then (`stay`). Its
poses are a whole stroke, from when the blade goes into the water, and it rests with the blade in the air, at about three quarters of them. The
colors in `lights` are its lantern, which stays on, and `glow` is the color of its light on the boat and on the water.

`float` is for a balloon, far over the hills: it goes the way of the wind, from one end of the `path` to the other, comes down little by little, and
lights its flame to climb. `going` is its picture with the flame out, and `rising` are the poses of the flame, whose colors go in `lights`. It is behind
the trees and the mountains, and does not come in a strong wind.

Those of the water (`swim`, `drift`, `jump`, `dive`, `plunge`, `slide` and `row`) take no `path`: they are all over the lake, and go another way each time. Give the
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
