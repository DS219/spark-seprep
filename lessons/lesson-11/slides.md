---
theme: default
title: DS 219 - Check Your Work with GitHub Actions
info: |
  Lesson 11: continuous integration with a GitHub Action that lints Markdown on every pull request.
author: Sally O'Malley
colorSchema: dark
aspectRatio: 16/9
canvasWidth: 980
presenter: true
browserExporter: true
exportFilename: ds219-lesson-11
lineNumbers: true
---

<div class="eyebrow">Fall 2026 · Lesson 11</div>

# Check your work with<br><span class="accent">GitHub Actions</span>

<p class="lede">Every pull request, checked automatically</p>

<div class="footer-note">Sally O'Malley · DS 219</div>

<!--
Students need their Assignment 6 repo cloned, plus Podman or Node.js. Checkpoints 1 and 2 were due before class, so every repo should have README.md, SPEC.md, and AGENTS.md to lint.
-->

---

# What is a GitHub Action?

A script that **GitHub runs for you** when something happens in your repo.

- Someone opens a pull request → run the tests
- Someone merges to `main` → build and publish the site
- Every change is checked **before** it reaches `main`

<p class="lede">This is <strong>continuous integration (CI)</strong>.</p>

<!--
Ask: who has seen a green check or red X on a GitHub PR? That's an Action.
-->

---

# You've already used one

The course site is built and published by an Action in our repo.

```text
spark-seprep/.github/workflows/pages.yml
```

Push slides to `main` → GitHub builds every lesson → the site updates.

<p class="lede">Today: one for <em>your</em> repo.</p>

<!--
Optional: open the Actions tab on DS219/spark-seprep and show a "Deploy course site" run.
-->

---

# Today: lint your Markdown

Every project has `README.md`, `SPEC.md`, and `AGENTS.md`.

A **linter** checks files for mistakes:

- code blocks with no language
- broken lists and tables
- headings that skip a level
- bold text pretending to be a heading

<p class="lede">Works for every project, no matter the language.</p>

---

# Two files

| File | Job |
| --- | --- |
| `.github/workflows/markdown-lint.yml` | **When** to run and **what** to run |
| `.markdownlint-cli2.jsonc` | **Which rules** apply |

<p class="lede">GitHub runs any YAML file in <code>.github/workflows/</code>.</p>

---

# The whole workflow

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

<!--
Show it whole first, then walk through each part on the next slides. YAML is indentation-sensitive: spaces, not tabs.
-->

---

# `name` and `on`: when it runs

```yaml
name: Lint Markdown

on:
  pull_request:
  push:
    branches: [main]
```

- `name`: the label in the Actions tab and on the PR
- `pull_request`: every PR, and again on every push to it
- `push` to `main`: includes merges, so `main` stays checked

---

# `jobs` and `runs-on`: where it runs

```yaml
jobs:
  markdownlint:
    runs-on: ubuntu-latest
```

- A workflow has one or more **jobs**
- `markdownlint` is the job name, and the check name on your PR
- `runs-on`: GitHub starts a **fresh Ubuntu VM**

<p class="lede">It starts empty and is thrown away after. Same start every time.</p>

---

# `steps`: what it does

```yaml
    steps:
      - uses: actions/checkout@v7
      - uses: DavidAnson/markdownlint-cli2-action@v25
        with:
          globs: "**/*.md"
```

1. **checkout**: copy your repo onto the empty VM
2. **markdownlint**: check the files
   - `@v25` pins the version, so it can't change under you
   - `"**/*.md"` means every `.md` file in every folder

<!--
Almost every workflow starts with checkout. Without it, the VM has no files.
-->

---

# The config: which rules

```jsonc
{
  "gitignore": true,   // skip what .gitignore skips
  "config": {
    "default": true,   // turn on all rules...
    "MD013": false,    // ...except line length
    "MD033": false,    // ...inline HTML (images, badges)
    "MD041": false     // ...and "first line must be a heading"
  }
}
```

- Every rule has a number, like `MD040`
- `gitignore`: don't lint `venv/` or `node_modules/` on your laptop

<!--
The same file is read by the Action and by the local command, so local and CI results match.
-->

---

# What happens on a PR

1. You push to a PR branch
2. GitHub starts a VM, copies your repo, runs markdownlint
3. Problems go to the log
4. Any problem → **red ✗**. None → **green ✓**
5. Fix, push again, it reruns on the same PR

<p class="lede">It only reports. It never changes your files.</p>


---

# Is this free?

**Public repos: yes.** Standard GitHub-hosted runners cost nothing, with no minute limit.

**Private repos:** a monthly credit, then pay per minute.

| Plan | Included each month |
| --- | --- |
| Free | $12 (about 2,000 Linux minutes) |
| Pro / Team | $18 |
| Enterprise | $300 |

<p class="lede">Linux runner: $0.006/minute. Our check: about 10 seconds.</p>

<!--
The VMs are real cloud machines and cost GitHub real money. Short runs just make each one cheap. Paying customers (private-repo overage, larger runners, Team and Enterprise plans) cover the cost, and free open-source CI keeps developers on GitHub. Without a payment method on file, usage is blocked when the credit runs out, so nobody gets a surprise bill. Larger runners are billed even on public repos. Source: docs.github.com/en/billing/concepts/product-billing/github-actions
-->

---

# Reading a failure

```text
README.md:12 error MD040/fenced-code-language
  Fenced code blocks should have a language specified
```

| Part | Meaning |
| --- | --- |
| `README.md:12` | File and line |
| `MD040/fenced-code-language` | The rule |
| The rest | What to change |

---

# Fix it on your laptop

```bash
# With Podman
podman run --rm -v "$PWD:/workdir" \
  docker.io/davidanson/markdownlint-cli2 --fix "**/*.md"

# With Node.js
npx markdownlint-cli2 --fix "**/*.md"
```

`--fix` repairs what it safely can and lists the rest.

Then **always** run `git diff`.

---

# Auto-fix isn't always right

On our course repo, `--fix` renumbered the bash practice steps:

```text
Before:  1, 2, 3 ... 13
After:   1, 2, 1, 2, 1, 2 ...
```

The steps continue across section headings on purpose.

<p class="lede">Check what the tool changed. Same rule as checking your agent.</p>

<!--
Show PR #80 on DS219/spark-seprep: three commits. 1) add workflow + config, 2) auto-fixes, 3) the 38 issues fixed by hand. We turned off MD029 for our repo because of this.
-->

---

# Our repo went through it too

[DS219/spark-seprep PR #80](https://github.com/DS219/spark-seprep/pull/80)

| Commit | What |
| --- | --- |
| 1 | Add the workflow and config |
| 2 | `--fix`: 239 issues down to 38 |
| 3 | The 38 fixed by hand |

<!--
Click through each commit's diff. Point out the code-fence languages in commit 3, and the git-create-repo.md file that was actually broken when rendered.
-->

---
layout: center
class: text-center
---

# Activity: add it to your project

<p class="lede" style="margin: 1.5rem auto">Branch → add both files → open a PR →<br>watch it fail → fix → green ✓ → merge</p>

<p><a href="https://github.com/DS219/spark-seprep/blob/main/class-practice/markdown-lint-action.md">class-practice/markdown-lint-action.md</a></p>

<!--
About 30 minutes. Students copy the workflow exactly and use the student config from the activity, not the spark-seprep one. If a check passes on the first try, have them add a code block with no language to see a failure. Extras at the end: status badge, required check.
-->
