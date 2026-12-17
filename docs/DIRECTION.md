# Toy City — creative direction

Written 11 December 2026. A proposed direction, not an approved brand identity.
Toy City has not commissioned, seen or approved any of this.

---

## Where the idea comes from

Three things in the client's own material, not from a toy-store reference board.

**The logo is a house.** The O of TOY is a roof with a chimney, and the chimney
is the dot of the i. Nobody has been using that. The previous build took the
logo's four colours and dropped the building.

**The shop is called City.** Not Toy Box, not Toy Land. A city is a thing with
districts you walk between, and a city needs wayfinding.

**Ninety-nine of the 173 products are things you construct.** Building Toys is
55 and Arts & Crafts is 44. This is not a shop that mainly sells things to
watch; it is a shop that mainly sells things to make. The next two categories,
Activity Toys at 26 and Dolls & Playsets at 17, are both hands-on too.

So: **the catalogue is a city, and the site is its plan.**

The discipline is not cartoon buildings. It is the graphic language of transit
maps, street signage and architectural plan drawing: flat colour used as
information, heavy signage type, hard geometry, air between things. That
tradition is adult, legible and confident, which is what a parent spending $65
needs, and it is genuinely playful, which is what the shop is.

## References, and what is worth taking

**Camden Market / TfL line diagrams (Beck, and the modern TfL manual).** A
fixed colour per line, never reused, never decorative. You learn the system
once and then navigate by colour alone. *Taking:* one colour per category,
fixed across the whole site. *Not taking:* the diagram itself.

**Isotype (Neurath/Arntz).** Quantity shown by repeating a unit, not by a
number alone. *Taking:* the directory shows district size as a measured bar, so
"55 toys" is something you see before you read. *Not taking:* pictograms, which
would slide into cartoon decoration.

**Lego's own packaging grid (and the Lego.com age filter).** The age mark is
the single most prominent thing on a toy box after the product. *Taking:* age
as a first-class visual element, not a grey chip. *Not taking:* their colour
language, which is a different brand's.

**Hay, and Normann Copenhagen's product pages.** Cut-out product photography on
white, composed at deliberately different scales so a page has rhythm without
any decoration at all. *Taking:* mixed-scale composition and white grounds.
*Not taking:* their Scandinavian neutrality, which would kill the brand.

## Colour

The previous build read the palette pixel by pixel off the logo and that
research was right, so the four hues stay. What changes is their job: they stop
being decorative blocks behind headings and become **a district code**.

| | | |
|---|---|---|
| Blue | `#185490` | Building Toys (55) |
| Yellow | `#E4B418` | Arts & Crafts (44) |
| Green | `#30783C` | Activity Toys (26) |
| Red | `#C03030` | Dolls & Playsets (17) |
| Teal | `#1C7A77` | Board Games (15) |
| Plum | `#8A3A6B` | Dolls & Figurines (7) |
| Orange | `#C4621B` | Books (5) |
| Slate | `#44566B` | Baby Accessories (4) |

The four logo colours take the four largest districts, so the brand's own
palette carries most of the catalogue. The other four are tuned to sit in the
same lightness and chroma band, so no one district shouts.

**Rules.** A district colour appears in exactly three places: the district chip,
the rule across the top of a product card, and the band on a district page. It
is never a page background, never a gradient, never behind body text. This is
how the brief's ban on "excessive primary-colour usage" is honoured while still
using the client's real colours: they only ever carry information.

**Grounds.** White behind anything near a product, because the photography is
cut out on white and a cream ground puts a grey halo around all 171 images.
Deep logo-blue `#0E3257` for the masthead and the closing band. Ink `#16222E`,
a blue-black so text belongs to the palette.

**One action colour.** Yellow `#E4B418` is the only colour on a buy or enquire
control, anywhere, in both languages. Kept from the previous build, which got
this right.

## Type

Changing. Fredoka and Nunito Sans are the friendly-rounded pairing every
children's brand uses; they are safe and they are why the old site reads as
generic.

**Archivo**, one superfamily, with its **width axis** as the contrast.

- Signage headlines: Archivo Expanded, 700. Wide, flat-sided, a street sign.
- Body and UI: Archivo, 400 and 500.
- Prices, counts, ages: Archivo 600, tabular figures, so columns of numbers line
  up down a grid of cards.

One family keeps the page coherent; the width jump between Expanded and normal
gives it the personality that two unrelated faces usually have to supply. It is
a signage face, which is the whole idea, and it is not a rounded face, so the
page addresses the parent rather than the child.

Arabic: **Cairo**, a geometric Arabic sans with a matching weight range. Not a
Naskh: a Naskh would make a toy shop read as a bookshop, and Cairo sits
naturally beside a grotesque. Arabic sets at `line-height: 1.85`, zero
letter-spacing, no uppercase transform, and gets its own size scale because
Cairo runs small at the same px as Archivo.

## Composition

Not hero, categories, grid, about, footer.

1. **Masthead.** Deep blue, thin, sticky. Search lives here, not in the page.
2. **The plan.** Signage headline on the left with one hard fact under it. On
   the right, five real products at deliberately different scales, placed like
   buildings of different heights along a block. Asymmetric, no card frames.
3. **The directory.** Eight districts as a signage board. Each row carries its
   colour, its name, a measured bar for its size, its count, and one real
   product. This is the main navigation and it replaces the old coloured tiles.
4. **The age ruler.** Six bands drawn as a ruler. Honest: it shows how many
   toys in each band have an age the manufacturer actually stated, because only
   59 of 173 do. Clicking a band filters.
5. **One district, opened.** Full bleed, four products at mixed scale, so the
   page has one moment where product photography is large.
6. **The gift finder.** Its three questions shown inline on the homepage, not a
   button promising a quiz. You can start answering where you stand.
7. **Closing band.** Deep blue. Delivery, Instagram, and the Wakilni handoff
   stated plainly.

Every section earns its place: two are navigation, one is the catalogue's one
real editorial problem (age), one is product photography at size, one is the
differentiating tool.

## Motion

One orchestrated entrance on the hero. Hover: a card's photo scales 1.03 inside
its frame and its colour rule grows from 4px to 6px. Nothing else moves on
scroll. All of it behind `prefers-reduced-motion`.

## What this direction must not become

No rainbow. No pastel. No rounded white cards with a soft grey shadow. No
gradient washes. No cartoon decoration. No stock illustration. No cream-and-
serif. No tracked-out all-caps eyebrow over every heading. No arrows glued to
button text.
