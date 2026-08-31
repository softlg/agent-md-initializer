# agent-md-initializer

[简体中文](README.zh-CN.md)

Evidence-based initialization for repository agent instructions.

`agent-md-initializer` helps coding agents create, audit, and safely update a repository's `AGENTS.md` from observable codebase facts. It applies first-principles reasoning instead of generic boilerplate.

## What it does

- Locates the repository boundary and applicable nested instructions.
- Builds an evidence map from manifests, scripts, CI workflows, tests, and source layout.
- Separates facts, conventions, and assumptions.
- Supports initialize, audit, and minimal update modes.
- Produces concise, operational guidance with commands and quality gates.
- Preserves existing instructions and avoids unrelated source changes.

## Use

Invoke the skill in a repository:

```text
Use $agent-md-initializer to initialize or audit AGENTS.md for this repository.
```

For a deterministic repository inventory:

```bash
python scripts/inspect_repo.py --path .
```

## Output contract

A generated root guide normally covers:

1. Scope and purpose
2. System map and boundaries
3. Working agreement and generated-file boundaries
4. Verified setup, lint, test, and build commands
5. Change and safety rules
6. Completion checklist
7. Assumptions and open questions

Commands and architecture must be verified from the repository. Unknowns are labeled instead of invented.

## Repository layout

- `SKILL.md`: skill entrypoint and operating contract
- `references/first-principles.md`: reasoning lens
- `references/agent-md-template.md`: output outline and schema decisions
- `scripts/inspect_repo.py`: dependency-free repository inventory
- `agents/openai.yaml`: UI metadata and invocation policy

## Validation

Run the Codex skill validator after changes:

```bash
python quick_validate.py path/to/agent-md-initializer
```

The inventory script requires Python 3.8+ and has no third-party dependencies.
