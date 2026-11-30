# Agent instructions

Archimedius is a cross-platform Python/Tkinter desktop app for organizing media files by metadata. See [PROJECT.md](./PROJECT.md) for architecture and module structure.

## No comments

Code carries its meaning in names, types and tests. A comment stays only when it is a license header, a tool directive naming its rule (`# noqa: E402`, `eslint-disable-next-line no-console`), a docstring or `/** */` on a public API, or a link to the outside constraint. Where a comment would explain a surprise, reshape the code: rename, extract, type or test it. `python check_comments.py` enforces this in pytest and CI.

## Agent skills

### Issue tracker

Issues and PRDs live in GitHub Issues for `mikeallisonJS/media_organizer`. See `docs/agents/issue-tracker.md`.

### Triage labels

Five canonical triage roles mapped to GitHub label strings (defaults). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout: `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

### PR review feedback

When addressing review comments on an open PR, use `.claude/skills/handle-pr-review/SKILL.md`
