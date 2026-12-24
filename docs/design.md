# Design

The site's visual system first, then the components built on it. Read this
before changing markup or styles.

## Principles

- **Quiet, with a little depth.** Structure comes from type, whitespace and
  thin rules. The page is lightly tinted, and self-contained items (cards,
  follow links, publications) are white paper resting on it with a faint
  shadow. No gradients
  or tinted panels in the content area; the hero is the one place for colour
  and image, and the deep indigo footer closes the page.
- **One accent, used sparingly.** Dusty grape marks what is current or
  interactive, and where a section starts: heading icons, the current page in
  the nav, a hovered link, the bar on each section's rule.
- **Whitespace, not lines, between columns.** Main and aside are set apart by
  space and type size; no vertical line divides the page.
- **Few shapes.** One radius (`--radius`), one rule (`--rule`). A new component
  uses these before adding its own.
- **Sizes from the scale.** Text sizes come from `--step-*`.

## Stylesheets

Every page loads, in this order:

1. Google Fonts: one stylesheet for Archivo Black, Montserrat and Space Grotesk.
2. Font Awesome 5.6.3 from its CDN, for icons (`<i class="fas fa-…">`).
3. `/pure-min.css`: Pure 3.1.0, a reset (normalize.css) and the `pure-g` grid.
4. `/grids-responsive-min.css`: Pure's responsive units (`pure-u-md-*`,
   `pure-u-lg-*`).
5. `/styles.css`: the site's own styles.

Both Pure files are vendored: replace them with a newer release, never edit
them. Every change goes in `styles.css`.

Pure deliberately has no typography, so `styles.css` sets the base: a root
size of 16px rising to 17, 18, 19 and 20px at 576, 768, 992 and 1200px,
heading sizes, spacing (`--space`), lists, figures and `.container`. A
`figcaption`, on every page, is `--step--2` in `--dark-color2`, set off by a
pacific blue rule on its left, so it does not read as body text. There is no
dark mode: the site is designed for light only.

## Colour

### Palette

Defined once in `:root` in `styles.css`. Nothing outside `:root` writes a hex
value.

| Token | Value | Used for |
| - | - | - |
| `--space-indigo` | `#272649` | Headings, body text, shadows, the footer |
| `--vintage-grape` | `#52506d` | Header background, secondary text |
| `--dusty-grape` | `#6f58a1` | The accent, through `--accent-color` |
| `--pacific-blue` | `#6ab0b7` | Link underlines, hover borders, meta icons |
| `--spicy-orange` | `#d74e09` | Not used: tried as the accent and dropped as too loud |
| `--bright-lemon` | `#ffeb3b` | Not used yet |
| `--azure-mist` | `#e1eff1` | Photo backgrounds while loading |
| `--platinum` | `#f7f9fc` | Text on dark, the base of the page tint |
| `--white` | `#ffffff` | Paper: cards, follow links, publications |

### Roles

Rules use a role where one fits, and a palette name only where the colour
itself matters (a gradient between two named colours, say).

| Role | Resolves to |
| - | - |
| `--primary-color` | `--space-indigo` |
| `--primary-color-light` | `--pacific-blue` |
| `--secondary-color` | `--azure-mist` |
| `--white-color` | `--platinum` |
| `--page-color` | azure mist 40% into platinum: the page background |
| `--paper-color` | `--white` |
| `--text-color` | `--space-indigo` |
| `--dark-color` | `--space-indigo` |
| `--dark-color2` | `--vintage-grape` |
| `--accent-color` | `--dusty-grape` |
| `--focus-color` | `--primary-color`: keyboard focus outlines, which need 3:1 against the page (pacific blue gives 2.24:1) |

### Tints

A translucent version of a palette colour uses its channel token, never an
`rgba()` literal:

```css
border-bottom: 1px solid rgb(var(--space-indigo-rgb) / 0.12);
```

Channel tokens: `--space-indigo-rgb` (0.12 in `--rule`, 0.04 to 0.06 in
`--shadow-paper`) and `--platinum-rgb` (text and rules on the indigo footer, at
0.15 to 0.78). A tint of another palette colour adds its channel token to
`:root` beside these, with the same three numbers as the hex value.

The sticky nav is opaque on purpose: a translucent background with
`backdrop-filter` has to be re-blurred on every frame and makes scrolling
stutter.

## Type

- **Body:** `"Montserrat", "Space Grotesk", sans-serif`.
- **Headings** (`h1` to `h6`, `.sub-heading`): `"Montserrat", "Archivo Black",
  sans-serif`, weight 800, in `--primary-color`, with balanced line breaks
  (`text-wrap: balance`) so a title never ends on one word alone. In `<main>`,
  `h1` and `h2` are tracked in by 0.02em and `h3` by 0.01em. An icon at the start of a
  heading in `<main>` takes `--accent-color`.
- **Body copy** in `<main>` is `--text-color`. Outside `<main>`, `p`, lists and
  similar are `--dark-color2`.
- **Bold** (`<strong>`) in body copy marks what ARMADA contributes: what it
  trains, builds or delivers, not the problem it addresses. A paragraph that
  only states the problem has none. A reader skimming the bold alone should
  get what the project does.
- **Links** in `<main>` take the text colour, underlined in pacific blue with a
  small offset; the underline turns to the accent on hover.
- **Labels** (the nav, stats labels, "Follow ARMADA", a publication's year and
  venue): uppercase, weight 700, letter-spacing 0.06em, at `--step--1` or
  `--step--2`.
- **The aside** runs a step smaller than the main text; see Aside.

### Scale

| Token | Size | For |
| - | - | - |
| `--step--2` | 0.75rem | Labels, meta, fine print |
| `--step--1` | 0.875rem | Nav, aside text, secondary text, project titles, authors, the footer |
| `--step-0` | 1rem | Body, card names, aside `h3`, follow links |
| `--step-1` | 1.25rem | Section and entry `h3`, publication titles, work package icons |
| `--step-2` | 1.6rem | Work package `h2`, figures |
| `--step-3` | 2.2rem | Spare, for a page `h1` that needs one |

Outside the scale on purpose: the hero's display sizes (`h1` 3rem, 4rem on
wide screens; `.sub-heading` 1.75rem, 2.5rem) and the base heading sizes
(`h1` 2rem to `h6` 1rem), which components override from the scale.

## Shape

- `--radius` (0.375rem): paper (cards, follow links, publications) and photos.
  Sections have no radius.
- `--rule` (1px of space indigo at 12%): the border of paper, the line above
  each section and entry, under the nav. Rules span the content, never the
  full window.
- `--shadow-paper`: a faint two-layer indigo shadow, at rest, on paper. Nothing
  else casts a shadow.
- **Accent bar**: each `.section` has a 2.5rem by 3px bar in the accent over
  the start of its rule, drawn by `.section::before`.

## Layout

Every page has the same frame:

```html
<body>
  <header>
    <div class="hero"><div class="hero-content">…</div></div>
    <svg class="bottom">…</svg>   <!-- the wave into the page -->
  </header>
  <nav class="site-nav" aria-label="Primary">…</nav>
  <main>…</main>
  <footer>…</footer>
</body>
```

The nav sits between `<header>` and `<main>`, not inside the header: it is
sticky, and a sticky element only sticks within its parent.

Layout uses Pure's grid: a `pure-g` holds units (`pure-u-*`) whose widths are
fractions, with responsive ones applying from a breakpoint. Add `gutters` to the
`pure-g` for space between units.

```html
<div class="pure-g gutters">
  <section class="main pure-u-1 pure-u-lg-2-3">…</section>
  <aside class="aside pure-u-1 pure-u-lg-1-3">…</aside>
</div>
```

- **Main and aside**: two thirds and one third from 64em (1024px), full width
  below. `.main` and `.aside` name the role; the `pure-u-*` classes size them.
  From 64em the aside stands 3rem off the main column, separated by whitespace
  alone. The aside is also raised by 7em (`position: relative; top: -7em`), so
  its logo breaks above the main column's first line and up past the nav's
  rule, giving the page a staggered, vertical rhythm. Only the logo sits in
  front of the nav (`.aside > .logo`, `z-index: 101`); the rest of the aside
  stays behind it, so on scroll its text and links pass under the nav's links
  instead of covering them.
- **Main text** is a touch smaller than the root (0.9375rem), with a line
  height of 1.65 and a little more space between paragraphs, so it breathes
  beside the aside.
- **Inset**: `class="main inset …"` indents a main column by one twelfth from
  64em, for the home page's rows under the intro. A row that needs the room,
  like the partner logos, takes `pure-u-lg-11-12` instead of `pure-u-lg-2-3`
  and runs from the indent to the right edge of the content.
- **Cards**: a `pure-g gutters` with one `pure-u-1 pure-u-lg-1-3` per card, the
  card inside it.
- **Container**: `.container`, at most 510, 700, 920 and 1130px wide at 576,
  768, 992 and 1200px.

Breakpoints: Pure's 35.5em (568px), 48em (768px), 64em (1024px) and 80em
(1280px) for the grid; in `styles.css`, 1025px (wider only, the hero), 480px
(the nav) and the root size steps. Use one of these before adding a new one.

## Components

Classes name what a thing is, not which page it is on. Each component is styled
once in `styles.css` and used wherever the pattern appears.

| Component | Class | Used on |
| - | - | - |
| Site navigation | `.site-nav` | every page |
| Header and hero | `body > header`, `.hero` | every page |
| Section | `.section` | call, candidates |
| Entry | `.entry` | winter school, summer school |
| Publications | `.pub-list`, `.pub` | index |
| Card | `.card` | candidates |
| Meta | `.meta` | candidates, call |
| Stats | `.stats` | candidates |
| Note | `.note` | candidates |
| Byline | `.byline` | blog index, blog posts |
| Tasks | `.tasks` | call |
| Item list | `.item-list` | index, call, winter school, summer school |
| Logo strip | `.logo-strip` | index |
| Follow | `.follow` | index |
| Button | `.button` | index |
| Post list | `.post-list`, `.post`, `.tag` | blog index |
| Blog post | `.blog-post`, `.blog-header`, `.back-link` | blog posts |
| Footer | `body > footer` | every page |

### Site navigation: `.site-nav`

Right after `<header>`. A single row of uppercase text links on the page
background, with a rule underneath that spans the content width, not the
window. On a page with an aside, from 64em the rule stops where the main column
ends, so the raised aside does not cross it. It scrolls up with the page and then sticks
to the top of the viewport. The current page's link carries
`aria-current="page"`, which underlines it in the accent; hover underlines in
pacific blue. The link list is copied into every page, so adding a page to the
nav means adding its link to all of them. An anchor target leaves 4rem
above it (`--nav-clearance`), so the sticky nav does not cover the heading a
link jumps to.

Only the main sections are in the nav: Home, Doctoral Candidates and Blog. The
call page, event pages and blog posts are reached from links in the content,
and keep the nav on their own pages; a blog post marks no link as current.

### Header and hero: `body > header`, `.hero`, `.hero-content`

The header is the gradient image `logos/armada-bg-gradient.png` over
`--dark-color2`, scrolling with the page: no `background-attachment: fixed`,
which made the image stand still while the page moved. The hero holds the `h1`,
the white logo (`#h-logo`) on every page, linking to the home page
(`<a href="/">`), and a `.sub-heading` in `--white-color`. The `svg.bottom` wave beneath it draws the transition into the
page background.

### Section: `.section`

A block opened by a rule, with no background, border or shadow. Used for each
work package and, on `candidates.html`, for the programme details and the
closing contact line.

```html
<section class="section wp-efficiency">
  <h2><i class="fas fa-tachometer-alt"></i> WP1: Efficiency</h2>
  …
</section>
```

- The accent bar marks its start (see Shape).
- A direct `h2` sets its icon beside the title, in the accent at `--step-1`.
- A direct `h3` is `--step-1`. A `<small>` inside it sits on its own line in
  `--dark-color2`, for a subtitle such as the lead partner.
- The `wp-<name>` class (`wp-efficiency`, `wp-grounding`, `wp-explainability`,
  `wp-soundness`, `wp-guidance`) names a work package. No styles yet; it is
  the hook for giving each work package its own colour.

### Entry: `.entry`

One item of a kind in a list of them: each keynote on
`2026-univr-winterschool.html`, each lecture on `2026-cnrs-summerschool.html`.
An `h3` title, with an optional
`<small>` subtitle (the speaker's affiliation), then paragraphs. Styled like a
section for now; a separate name so the two can diverge.

### Publications: `.pub-list`, `.pub`

On `index.html` for now; built to move to a page of its own unchanged. An
`ol.pub-list` marked `reversed`, newest first, each item an `li.pub` on paper
(like a card, but not a link as a whole).

```html
<li class="pub">
  <p class="pub-meta"><span class="pub-year">2025</span> · EDBT</p>
  <h3 class="pub-title"><a href="…pdf">Title</a></h3>
  <p class="pub-authors">Surname, I., Surname, I., …</p>
  <p class="pub-venue">Proceedings of …</p>
  <p class="pub-abstract">One or two sentences.</p>
  <p class="pub-links"><a href="…pdf"><i class="fas fa-file-pdf"></i> PDF</a></p>
</li>
```

- `.pub-meta`: year (in the accent) and venue acronym, as an uppercase label.
  A post's `.post-meta` shares its rules.
- `.pub-title`: the title, linking to the paper. Indigo, underlined only on
  hover.
- `.pub-authors` and `.pub-venue`: `--step--1` in `--dark-color2`, the venue in
  italics.
- `.pub-links`: one link per resource, each with an icon in pacific blue: PDF
  now, and DOI, BibTeX, slides or code as they exist. Only list what exists.
  When the paper has a blog post, its `.button` ("Continue with the blog") comes
  first in this row.

### Card: `.card`

A person, as one link to their profile: on `candidates.html`, three to a row
from 64em, each in its own Pure unit, which the card fills.

```html
<div class="pure-u-1 pure-u-lg-1-3">
  <a class="card" href="…">
    <div class="card-top">
      <div class="card-photo"><img src="/images/candidates/dc1.png" alt="Full Name" /></div>
      <div class="card-title"><h3>Full Name</h3></div>
    </div>
    <div class="meta">
      <span><i class="fas fa-university"></i> Host institution</span>
      <span><i class="fas fa-map-marker-alt"></i> Country</span>
      <span><i class="fas fa-flag"></i> Nationality</span>
    </div>
    <p class="card-text">Project title</p>
  </a>
</div>
```

White paper: `--paper-color`, `--rule` border, `--radius`, `--shadow-paper`. Hover turns the border
pacific blue; keyboard focus draws an outline in `--focus-color`. The photo is about
5:5.7, cropped to fit. In a card, the first `.meta` part takes a line of its
own.

### Meta: `.meta`

Small facts about something: `--step--2`, weight 600, `--dark-color2`, each
fact optionally led by an icon in pacific blue. The card's institution, country
and nationality; a task's partner on `call.html` (`<span class="meta">`).

### Stats: `.stats`

A row of figures on `candidates.html`: a `pure-g stats` of `<p>` units, two per
row, four from 48em. Each `<p>` holds a label `<span>` and a value `<strong>`;
the value shows large above the uppercase label, with a pacific blue line to
the left. The markup keeps the label first, so it reads in that order.

### Note: `.note`

A secondary paragraph at `--step--1`, such as the funding details under the
stats.

### Tasks: `.tasks`

The task list of a work package on `call.html`: a `ul.tasks` of plain `li`
without bullets, each with a `.task-name` (weight 600) and a `span.meta` for
the partner.

### Item list: `.item-list`

A list whose items lead with a label: `<li><strong>Label:</strong> text</li>` or
a name in `<b>`. Key innovations and events on `index.html`, supervisors on
`call.html`, speakers on the event pages. No styles of its own yet; it
is the hook for styling these lists together.

### Aside: `.aside`

The side column, a third as wide as the main text, so it runs a step smaller:
`--step--1` text with a line height of 1.55, `h3` at `--step-0`, and more space
between items and before each heading. The follow links inside it stay at
`--step-0`.

Every aside is an `<aside>` and follows one pattern, so the pages differ in
content, not in shape:

1. The logo, decorative, so with an empty `alt` and no size in the markup:
   `<img src="/logos/armada-logo-c-v.png" alt="" class="logo" />`.
2. Optionally a `.follow` block: Follow ARMADA on the home page, Share this
   post on a blog post.
3. Blocks, each an `h3` with an icon and a title in title case without a
   trailing colon, separated by `<hr />` when there is more than one.
4. Facts as `<p><strong>Label:</strong> value</p>` (dates, location, authors,
   venue); people and items as an `ul.item-list`, each name in `<strong>`.

The call page's aside keeps its published wording, as `voice.md` says.

### Logo strip: `.logo-strip`

A wrapping row of partner logos on `index.html`, from `logos/`, each at most
150 by 60px, or 250px wide with `class="wide"` for wide marks.

### Follow: `.follow`

The project's LinkedIn and GitHub, prominent at the top of the home page's
aside: an uppercase `.follow-label`, then one `a.follow-link` per network, full width,
on paper like the cards, with the network's icon in pacific blue and an arrow in
the accent. The footer
repeats the same links in small; change both together. A blog post uses the
same block at the top of its aside, labelled "Share this post", with one
LinkedIn share link (`https://www.linkedin.com/sharing/share-offsite/?url=`
and the post's encoded URL).

### Button: `.button`

A link that asks the reader to act: the home page's "Continue with the blog" in
a publication's `.pub-links`. A paper-coloured link with an accent border and
text; hover fills it with the accent and turns the text white. Inline icons sit
before the label. A variant is a modifier class that overrides
`--button-color` (border, text, hover fill), `--button-paper` (resting fill) or
`--button-padding`, rather than a copy of the rule. It is an `<a>`, not a `<button>`, because it navigates.

### Post list: `.post-list`, `.post`, `.tag`

The blog index, `blog/index.html`: an `ol.post-list`, newest first, each
`li.post` a paper card built like a publication (`.pub`), with the same rules.
A `.post` holds a `.post-meta` line (the date in a `<time>`, then the tag), the
`h2.post-title` linking to the post, a one-sentence `.post-summary` and a
`.byline`. `.tag` is in the accent, like `.pub-year`. The aside explains
the tags.

### Blog post: `.blog-post`, `.blog-header`, `.back-link`

One page per post, in `blog/`, using the main and aside layout. The `<article
class="main blog-post">` opens with a `.blog-header`: a `.back-link` to the
blog index, a `.post-meta` line with the date and tag, the `h1` and a
`.byline`, and is set off from the body by a rule. The `.byline` says who wrote
the post and nothing else: "By" and the authors, linked, with their role where
it helps ("ARMADA doctoral candidates"), then "· Edited by" and the editor if
there is one; it is `--step--1` in `--dark-color2`,
the names in weight 600. The aside follows the aside pattern above, with a share block. Body
headings are `h2` at `--step-1`, well below the title, so a long post reads as
one article rather than a stack of pages; a Paper post ends with Citation and
Further Reading, and any post made with a generative model ends with the
Declaration on Generative AI. Every rule below is scoped
to `.blog-post`. Source code is a `pre` block on paper at `--step--2`, and
inline `code` in a sentence a small monospace tint. A code listing takes its label as the
`figcaption` of its figure.

### Footer: `body > footer`

A deep indigo band (`--dark-color`) closing every page, with platinum text at
78%, white links and strong text, and its rules in platinum at 15%. The same
markup on every page, copied into each:

- `.funding` (two thirds from 48em): the EU flag (`.eu-logo`, as supplied) beside "Funded by the European
  Union", the Horizon Europe grant (101168951, linking to CORDIS) and the Swiss
  SERI co-funding (SBFI No. 24.00005).
- `.contact` (one third): the project address as a `mailto:` link, then
  LinkedIn and GitHub.
- `.fineprint`: the EU disclaimer and the copyright, small, under a rule.

The funding statement and the disclaimer are required by the grant: change
their wording only on instruction. A change to the footer is made on every
page.

## Known issues

To fix on purpose, not in passing:

- **Older sizes.** The hero and the side column logo still set their own
  sizes outside the scale.
- **Mixed indentation** in `styles.css`: rules are indented by two spaces up to
  the footer and start at column 0 after it. Match the surrounding block.
