# Lesson 11: Check Your Work with GitHub Actions

Continuous integration with a GitHub Action. Students learn how a workflow file
is structured, then add a Markdown linter to their Assignment 6 repos, watch it
fail on a pull request, fix the issues, and merge on a green check.
Uses the same Slidev tooling and shared visual system as the other course lessons.

## Present

Requires Node.js 20.12 or newer.

```bash
cd lessons/lesson-11
npm ci
npm run dev
```

Press `P` for presenter mode. Build or export for offline use:

```bash
npm run build
npm run export
```

## Materials

- [Slides](slides.md), with speaker notes
- [Markdown lint activity](../../class-practice/markdown-lint-action.md)
- [PR #80](https://github.com/DS219/spark-seprep/pull/80): the same change in this repo, in three commits
