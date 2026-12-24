# ARMADA-DN.github.io

Website of the ARMADA doctoral network, Reliable Conversational Data
Exploration, served at [armada-dn.eu](https://armada-dn.eu).

Hand-written HTML and CSS with no build step.

## Preview locally

Pages link their assets with root-relative paths (`/styles.css`), so serve the
repository root rather than opening the files directly:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/>.

## Checking

Run the static checks before every commit that changes the site:

```sh
python3 tools/lint.py
```

It checks the rules in `docs/` that need no browser: balanced tags, no
presentation in the markup, root-relative paths that resolve, the head
metadata, classes the stylesheet or the design guide knows, hex values only in
`:root`, and that every path in the root is in the asset table below. A
non-zero exit lists what to fix.

The commit hooks in `.pre-commit-config.yaml` run on every commit: they refuse
a machine-local absolute path, check the commit message format, and run
[ruff](https://docs.astral.sh/ruff/), set up in `ruff.toml`, on `tools/`.
Install [uv](https://docs.astral.sh/uv/), then install the hooks once per
clone:

```sh
uvx pre-commit install
```

A clone set up before the hooks moved to pre-commit points git at the old
`.githooks/` directory, which no longer exists, and `pre-commit install`
refuses to run until that setting is gone. Remove it first, then install:

```sh
git config --local --unset core.hooksPath
uvx pre-commit install
```

To check a clone, `git config --get core.hooksPath` should print nothing, and
`.git/hooks/pre-commit` and `.git/hooks/commit-msg` should both exist.

`.github/workflows/lint.yml` runs `tools/lint.py` and the same hooks on every
pull request to `main`.

## Deployment

Every push to `main` runs `.github/workflows/pages.yml`, which runs
`tools/lint.py`, stops if it fails, and otherwise stages the site with
`.github/pages-stage.sh`: everything is copied into `_site/` except what
`.pagesignore` lists, and the deploy fails if a `doc` asset below would be
published anyway. A push to `main` is a deployment.

The Pages source is **GitHub Actions** (since 2026-10-04, PR #11). The custom
domain `armada-dn.eu` and **Enforce HTTPS** are set in **Settings → Pages**;
with Actions the `CNAME` file no longer decides the domain, but is kept.

### Checking a deploy

1. **Actions → Pages**: the run for the push is green.
2. <https://armada-dn.eu/> loads with its styles.
3. Doc assets are not published: <https://armada-dn.eu/AGENTS.md> and
   <https://armada-dn.eu/docs/voice.md> return 404.

To fall back to publishing the branch as-is, set the source to **Deploy from a
branch**, `main`, `/ (root)`. Doc assets are then public again.

## Assets

Every path in the repository root is either published as part of the site or
is a `doc` asset that describes it. Each `doc` row must be matched in
`.pagesignore`.

| Path | Kind | What |
| - | - | - |
| `index.html`, `candidates.html`, `call.html`, `2026-univr-winterschool.html`, `2026-cnrs-summerschool.html` | site | Pages |
| `blog/` | site | The blog: its index and one page per post |
| `styles.css` | site | The site's own styles |
| `pure-min.css`, `grids-responsive-min.css` | site | Pure 3.1.0, vendored, replaced, never edited |
| `logos/`, `images/`, `armada-logo.png`, `euflag.png` | site | Images |
| `redirects/` | site | Short paths to external URLs |
| `CNAME`, `LICENSE` | site | Domain record, licence |
| `README.md` | doc | This file |
| `AGENTS.md` | doc | Rules for coding agents |
| `CONTRIBUTING.md` | doc | How to propose a change |
| `docs/` | doc | Voice, design and content guides |
| `.github/` | doc | Deploy and lint workflows, stage script |
| `.pre-commit-config.yaml` | doc | Commit hooks, also run by CI |
| `ruff.toml` | doc | Ruff settings for `tools/` |
| `.gitignore` | doc | Git ignore list |
| `.gitidentity.example` | doc | Commit identity template |
| `.pagesignore` | doc | What the deploy leaves out |
| `tools/` | doc | The static checks and the hook scripts |
