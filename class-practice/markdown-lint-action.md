# Class activity: Check your Markdown with a GitHub Action

**Time: 30 minutes.** Do it in class with your Assignment 6 project repository.

A **GitHub Action** is a script that GitHub runs for you when something happens in
your repository, such as opening a pull request. You will add one that checks every
Markdown file (`README.md`, `SPEC.md`, `AGENTS.md`) for formatting mistakes, watch it
fail on a pull request, fix the mistakes, and merge when the check turns green.

This is called **continuous integration (CI)**: every change is checked automatically
before it reaches `main`. Real projects use the same idea to run tests, build
containers, and check code style. The course site you see in class is built and
published by an Action in this repository.

## What you need

| | Requirement |
| --- | --- |
| Your project repo | The repository you created for Assignment 6, cloned on your laptop. It must be public, or have Actions turned on under **Settings → Actions**. |
| git | Check with `git --version`. |
| Podman **or** Node.js | Podman to run the checker in a container (see [Install Podman](podman-install.md)), or Node.js to run it with `npx`. |

## 1. Start a branch (2 minutes)

```bash
cd <your project repo>
git checkout main
git pull
git checkout -b add-markdown-lint
```

## 2. Add the workflow file (5 minutes)

GitHub looks for workflows in `.github/workflows/`. Create the folder and a file in it:

```bash
mkdir -p .github/workflows
```

Create `.github/workflows/markdown-lint.yml` with this content:

```yaml
name: Lint Markdown

on:
  pull_request:
  push:
    branches: [main]

jobs:
  markdownlint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: DavidAnson/markdownlint-cli2-action@v25
        with:
          globs: "**/*.md"
```

Read it from the top:

- `on`: when to run. Here, on every pull request and every push to `main`.
- `runs-on`: GitHub starts a fresh Ubuntu machine for each run.
- `steps`: first copy your repository onto that machine (`checkout`), then run
  the Markdown checker on every `.md` file.

YAML cares about indentation. Use spaces, not tabs.

## 3. Add the checker settings (3 minutes)

Create `.markdownlint-cli2.jsonc` in the top folder of your repository (note the
dot at the start of the name):

```jsonc
{
  "gitignore": true,   // skip anything in .gitignore (venv, node_modules, build output)
  "config": {
    "default": true,   // turn on all rules...
    "MD013": false,    // ...except line length
    "MD033": false,    // ...inline HTML, such as images and badges
    "MD041": false     // ...and "the first line must be a heading"
  }
}
```

Every rule has a number, such as `MD040`. The full list is in the
[markdownlint rules](https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md).

Make sure your `.gitignore` lists `venv/`, `.venv/`, `node_modules/`, or whatever
folders your project generates. The checker skips them, so it will not try to fix
Markdown files that belong to packages you installed.

## 4. Open a pull request and watch it run (5 minutes)

```bash
git add .github/workflows/markdown-lint.yml .markdownlint-cli2.jsonc
git commit -m "Add markdownlint GitHub Action"
git push -u origin add-markdown-lint
```

Open a pull request on GitHub. Near the bottom of the PR you will see the
**Lint Markdown** check start. It takes about 15 seconds.

**It will probably fail.** That is the point: it found real problems in your files.

> If it passes on the first try, add a mistake so you can see a failure. Put a code
> block with no language at the end of your `README.md`, then commit and push:
>
> ````markdown
> ```
> echo hello
> ```
> ````

## 5. Read the failure (3 minutes)

Click **Details** next to the failed check, then open the **markdownlint** step.
Each problem is one line:

```text
README.md:12 error MD040/fenced-code-language Fenced code blocks should have a language specified
```

| Part | Meaning |
| --- | --- |
| `README.md:12` | File and line number |
| `MD040/fenced-code-language` | The rule that was broken |
| The rest | What to change |

## 6. Fix the problems on your laptop (10 minutes)

Run the same checker locally. Pick one:

```bash
# With Podman (no install needed beyond Podman)
podman run --rm -v "$PWD:/workdir" docker.io/davidanson/markdownlint-cli2 --fix "**/*.md"

# With Node.js
npx markdownlint-cli2 --fix "**/*.md"
```

`--fix` repairs what it safely can, such as missing blank lines and extra spaces,
and lists what is left. Before you commit, **look at what it changed**:

```bash
git diff
```

Automatic fixes are usually right, but not always. If a change makes the rendered
file worse, undo it with `git checkout -- <file>` and fix that file by hand.

Fix the remaining problems by hand. The most common ones:

| Rule | Problem | Fix |
| --- | --- | --- |
| `MD040` | Code block has no language | Change ` ``` ` to ` ```bash `, ` ```python `, or ` ```text ` |
| `MD036` | Bold text used as a heading | Change `**Usage**` to `## Usage` |
| `MD001` | Heading skips a level | Go from `#` to `##`, not `#` to `###` |
| `MD022` | No blank line around a heading | Add an empty line above and below |
| `MD034` | Bare URL | Wrap it: `<https://example.com>` or `[text](https://example.com)` |

Run the command again without `--fix` until it says `0 issues`.

You can also ask your coding agent: *"Run markdownlint-cli2 on this repo and fix
the issues. Show me the diff before committing."* Then review what it did.

## 7. Push, go green, merge (2 minutes)

```bash
git add -A
git commit -m "Fix Markdown lint issues"
git push
```

The check runs again on the same pull request. When it shows a green check, merge
the pull request. From now on, every PR in your repository is checked automatically.

## Extra: add a status badge

Add this line near the top of your `README.md`, with your username and repository
name filled in:

```markdown
![Lint Markdown](https://github.com/USERNAME/REPO/actions/workflows/markdown-lint.yml/badge.svg)
```

The badge shows green or red depending on the latest run on `main`.

## Extra: require the check before merging

On GitHub, go to **Settings → Rules → Rulesets**, create a ruleset for `main`, and
turn on **Require status checks to pass** with the `markdownlint` check. Now a PR
cannot be merged until the check is green.
