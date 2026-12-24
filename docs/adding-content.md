# Adding content

How to add to the site without changing its design. Read this before adding a
page or an entry. What each component is, is in [design.md](design.md); how the
copy should read, in [voice.md](voice.md).

## Adding a page

The pages today: `index.html` (home), `candidates.html` (the doctoral
candidates), `call.html` (the 2025 call for candidates, now closed),
`2026-univr-winterschool.html` (the 2026 winter school in Verona),
`2026-cnrs-summerschool.html` (the 2026 summer school in Cargèse) and
`blog/index.html` (the blog index), with one page per post beside it in
`blog/`.

1. **Copy the page closest to the new one.** `call.html` or
   `2026-univr-winterschool.html` for a text page with a side column,
   `candidates.html` for a page of cards. Name an event page with its year
   first, as `2026-univr-winterschool.html` is.
2. **Set the `<head>`**, following "Head metadata" below: a title,
   description and URL of its own.
3. **Keep the frame**: the header with hero and `svg.bottom` wave, then the
   nav, `<main>` and the footer, as described in
   [design.md](design.md#layout). Change only the hero's `.sub-heading` and the
   contents of `<main>`.
4. **Decide whether it goes in the nav.** Only main sections do (Home, Doctoral
   Candidates, Blog). A call or an event page stays out of it and is linked from the
   content instead, but still carries the nav itself. An event page gets an
   entry in the home page's Events list, linked from both its title and its
   "Learn more". For a page that goes in,
   add its `<li>` to the nav on every page, with `aria-current="page"` on the
   new page's own link only.
5. **Use root-relative paths** for every asset and link (`/styles.css`,
   `/logos/…`), so the page works at any URL.
6. **Check it**: `python3 tools/lint.py`, then locally (see the README) at
   both a wide window and a narrow one.

A new file or directory at the root that is not part of the site (notes,
sources, tooling) goes in `.pagesignore` and in the README's asset table as a
`doc` asset, in the same commit. Otherwise it is published.

## Head metadata

The pattern every page follows, in this order. Of the lines after the title,
only the description, the two URLs and the `og:title` and `og:description`
change from page to page; `tools/lint.py` checks that each is there.

```html
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>ARMADA …</title>
<meta name="description" content="…" />
<link rel="canonical" href="https://armada-dn.eu/<page>.html" />
<link rel="icon" type="image/png" href="/logos/armada-mark-512.png" />
<link rel="apple-touch-icon" href="/logos/armada-mark-180.png" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="ARMADA Doctoral Network" />
<meta property="og:title" content="(the title)" />
<meta property="og:description" content="(the description)" />
<meta property="og:url" content="(the canonical URL)" />
<meta property="og:image" content="https://armada-dn.eu/logos/armada-share.jpg" />
<meta property="og:image:alt" content="The ARMADA logo, with the Horizon Europe funding statement and the EU flag" />
<!-- Google Fonts: preconnect to both hosts, then one stylesheet -->
<!-- Font Awesome 5.6.3 -->
<link rel="stylesheet" href="/pure-min.css" />
<link rel="stylesheet" href="/grids-responsive-min.css" />
<link rel="stylesheet" href="/styles.css" />
```

Titles start with "ARMADA" and name the page: "ARMADA Doctoral Candidates",
"ARMADA Winter School 2026", "ARMADA Call for Doctoral Candidates 2025". The
home page is "ARMADA: Reliable Conversational Data Exploration", and no two
pages share a title.

The description is one sentence, under about 160 characters, saying what the
page holds, in the voice of [voice.md](voice.md). The canonical URL and
`og:url` are absolute: `https://armada-dn.eu/` for the home page,
`https://armada-dn.eu/<page>.html` for the others. The favicon is the ARMADA
mark alone, cropped from `logos/armada-logo-c-v.png`; the share image is
`logos/armada-share.jpg`, the horizontal logo with the funding statement, on
white because some link previews show a transparent background as black.

## Adding an image

Images go in `images/`, named with the year first (`2026-<name>.<ext>`), 1600
to 2000 pixels wide and under 1 MB: twice the main column, so they stay sharp
on high-density screens. Photos are JPEG; diagrams, charts and screenshots are
PNG, which keeps lines and text crisp, and may be narrower: at least 900
pixels wide, the main column at high density, still under 1 MB. Avoid GIF: use
one only when the animation is the point, within the same limits as a
diagram.

A camera original is tens of megabytes; resize it before adding it, for
example with `sips -s format jpeg -s formatOptions 75 -Z 1600 <original> --out
images/<name>.jpg` on macOS.

## Adding a doctoral candidate

On `candidates.html`, inside the `pure-g gutters` grid of their work package
section.

1. **Photo**: `images/candidates/dc<N>.<ext>`, where `<N>` is the candidate's
   number (1 to 15 today). A portrait, cropped by the card to about 5:5.7.
2. **Card**: copy an existing card, the `<a class="card">` together with the
   `<div class="pure-u-1 pure-u-lg-1-3">` around it, and change, in order:
   - `href`: the candidate's public profile.
   - The photo `src`, and its `alt`: the candidate's full name.
   - The `h3`: the full name.
   - The three facts in `.meta`, in this order: host institution
     (`fa-university`), country of the host (`fa-map-marker-alt`), nationality
     (`fa-flag`).
   - `.card-text`: the project title. The existing titles mix title
     case and sentence case, and which one is meant is not decided yet: copy
     the title as the candidate gives it, and ask before changing the case of
     any.
3. Keep the cards in each section in order of candidate number.

## Adding a work package

On `candidates.html`, a `<section class="section wp-<name>">`, the `wp-<name>`
class naming it. It opens with `<h2><i class="fas fa-…"></i> WP<N>: <Name></h2>`,
then the grid of cards. A work package has the same icon on
every page: WP1 Efficiency `fa-tachometer-alt`, WP2 Grounding `fa-anchor`, WP3
Explainability `fa-comments`, WP4 Soundness `fa-shield-alt`, WP5 Guidance
`fa-compass`.

The call in `call.html` is frozen: the copy in its `<main>` is a record of the
2025 call and is not edited (see [voice.md](voice.md)), so no work package or
task is added to it. For reference,
each work package there is an `article.section`: an `h3` with the icon,
"WP<N>: <Name>" and a `<small>` naming the lead partner, then a `ul.tasks`.
Each task is an `li` with:

- `.task-name`: `<b>T<N>.<M>:</b>` and the task title,
- a `span.meta`: "Partner: <institution> (<short name>)",
- an em dash, then the application link, or "Call closed." with the deadline.

## Adding a publication

On `index.html`, in `ol.pub-list` under "Publications & Results". Add a new
`li.pub` at the top: the list is newest first. Copy the existing one and change
each part, as described in [design.md](design.md#publications-pub-list-pub):

- `.pub-meta`: the year, then the venue's acronym.
- `.pub-title`: the title, linking to the paper's PDF or, without one, its DOI.
- `.pub-authors`: every author, in the form "Surname, I.", in the paper's order.
- `.pub-venue`: the full venue name as the publisher gives it.
- `.pub-abstract`: one or two sentences.
- `.pub-links`: one link per resource that exists. Code links to its
  repository under the [ARMADA-DN](https://github.com/ARMADA-DN) GitHub
  organization; when the work lives in another account, clone it under
  ARMADA-DN first and link the clone.

When the paper has a blog post, add a `.button` labelled "Continue with the
blog" as the first item in `.pub-links`, linking to the post; keep the paper's
own resources in `.pub-links`.

When there are more than a handful, the list moves to a page of its own; ask
before doing that.

## Adding a blog post

A post is `blog/<YYYYMMDD>-<slug>.html`, dated with its publication day, the
slug lowercase with hyphens: `blog/20261211-datakernelbench.html`. Its figures
go in `images/blog/<YYYYMMDD>-<slug>/`, named for what they show (`join.png`),
following "Adding an image". Copy `blog/20261211-datakernelbench.html` for a
Paper post, `blog/20261224-year-in-review.html` for any other.

1. **Use the head metadata and frame** from "Adding a page", with the site nav
   and no link marked current. The title starts "ARMADA Blog: …", the canonical
   URL is `https://armada-dn.eu/blog/<YYYYMMDD>-<slug>.html` and `og:type` is
   `article`.
2. **Set the layout** as an `<article class="main blog-post pure-u-1
   pure-u-lg-2-3">` with an `<aside class="aside pure-u-1 pure-u-lg-1-3">`,
   following the aside pattern in [design.md](design.md#aside-aside): the logo,
   then a "Share this post" `.follow` block with the post's LinkedIn share link.
   A Paper post adds a Paper Information block (Authors, Paper, Conference);
   another post adds what helps its reader, such as the events it covers.
3. **Start the article** with `<header class="blog-header">`: the `.back-link`
   to `/blog/` ("All posts"), the `.post-meta` line, the `h1` title and the
   `.byline`: "By" and the authors, and "· Edited by" and the editor if there
   is one; nothing else. The `.post-meta` line is the date in a `<time datetime>`, then
   one tag in `<span class="tag">`: Event, Paper, Dissemination or Opinion.
4. **Keep the article's own headings** as `h2`. A Paper post ends with
   sections for Citation and Further Reading; the authors are in the aside, so
   do not repeat their bio at the end, and Further Reading links the project
   page, code and paper. The code is the repository under ARMADA-DN, as for a
   publication, and so is any notebook opened from GitHub (Colab's
   `/github/ARMADA-DN/…` URLs). Links to material hosted elsewhere (a project
   site, slides, a dataset) are fine as long as the post also links that
   repository, which outlives them. Any post written or edited with a generative model ends
   with a Declaration on Generative AI (`section#generative-ai`) naming the
   model and what it was used for.
5. **Use figures and code** as the site does elsewhere: `<figure>` with `alt`
   text and a `<figcaption>` for every figure; write the caption so it makes
   sense without the paper. `<pre><code>` holds source code, labelled with a
   `<figcaption>` inside a `<figure>`.
6. **List it on the blog index**: a new `li.post` at the top of `ol.post-list`
   in `blog/index.html`, with the same date and tag, and a one-sentence
   summary.
7. **For a Paper post, link it from its publication** on `index.html`, as
   described under "Adding a publication".

## Adding a partner logo

On `index.html`, in `figure.logo-strip`.

1. Put the file in `logos/`, named with the partner's short name in lowercase
   (`kth.png`, `uzh.png`). PNG with a transparent background, unless the
   partner only supplies another format.
2. Add `<img src="/logos/<name>.png" alt="<partner's full name>" />`. Add
   `class="wide"` for a mark much wider than tall, so it gets 250px instead of
   150px.
3. The existing logos use the short name as `alt` (`alt="kth"`). A screen
   reader reads that out as is, so a new logo uses the full name instead.

## Adding a short link

`redirects/external-sites.json` maps short paths to external URLs (application
forms, say). Nothing in this repository reads it. Ask what does before adding
an entry, and how it should be tested.
