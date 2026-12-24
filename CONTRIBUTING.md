# Contributing

How to propose a change to the ARMADA site: a blog post, an event page, a
publication, a fix. Every change reaches the site as a pull request, and a
maintainer reviews it before merging, because a merge into `main` publishes the
site.

## Before you start

- Read the guide for your change: [voice.md](docs/voice.md) for copy,
  [design.md](docs/design.md) for markup and styles,
  [adding-content.md](docs/adding-content.md) for a new page, post or entry.
- Keep one topic per pull request: one post, one page, one fix.

## Set up

1. Clone `ARMADA-DN/ARMADA-DN.github.io` itself, not a fork. Collaborators on
   the site work on branches of this repository, so maintainers can review and
   adjust a pull request directly. If you cannot push a branch to it, ask the
   site admins for write access rather than forking.
2. Set your own commit identity for this clone, with the email of your GitHub
   account:

   ```sh
   git config --local user.name "<your name>"
   git config --local user.email <your-email>
   ```

   If you sign your commits, also set your key and turn signing on:

   ```sh
   git config --local user.signingkey <key-id>
   git config --local commit.gpgsign true
   ```

   These settings stay in this clone and are never committed. Before your first
   commit, check that `git var GIT_AUTHOR_IDENT` shows your own name and email.
   A clone set up with the old `.gitidentity` file: run the commands above with
   its values, then `git config --local --unset include.path` and delete the
   file.
3. Install [uv](https://docs.astral.sh/uv/), then the commit hooks:
   `uvx pre-commit install`. A clone that used the old `.githooks/` needs
   `git config --local --unset core.hooksPath` first. See
   [Checking](README.md#checking).
4. Create a branch from `main` for the change.

## Make the change

1. Follow the guide for your change.
2. Preview the site as described in [Preview locally](README.md#preview-locally).
3. Run the checks in [Checking](README.md#checking) and fix what they report.
   The same checks run on your pull request.

Write commit messages as `<type>(<scope>): <subject>`, with the subject in the
imperative: `content(blog): add the 2027 winter school post`. A commit made by
a coding agent ends its subject with `[BOT]`.

## Open the pull request

1. Push the branch and open a pull request against `main`. Maintainers may push
   small fixes to your branch; pull before you push again.
2. In the description, say what the change is, why, and how you checked it.

## If a coding agent helps you

The agent follows [AGENTS.md](AGENTS.md). You stay the author of its work, so:

- it commits only with the identity you set up, and asks you when none is set;
- it does not commit or push without your approval;
- you read every commit before pushing it, author line included
  (`git log -1 --format='%an <%ae>'`).
