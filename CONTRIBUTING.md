# Contributing

ResumeIQ is offline-first and CPU-first. Keep parsing, storage, and AI inference local unless the spec is explicitly changed.

## Rules

* Do not add cloud AI APIs to the core workflow.
* Keep models, databases, resumes, secrets, and build outputs out of Git.
* Update docs when scope, setup, or demo behavior changes.
* Run the Phase 3 audit before submission.

## Semantic Commits

Use `type(scope): summary`.

Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`, `build`, `perf`, `security`.

Examples:

```text
feat(parser): add pdf upload
docs(audit): add phase 3 checks
ci(local): add gitlab runner audit
```

## Local Checks

```bash
python scripts/repo_audit.py --all
pre-commit run --all-files
```

The GitLab CI job is intended for a local runner tagged `local`.
