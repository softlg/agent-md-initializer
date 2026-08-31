---
name: agent-md-initializer
description: Initialize, audit, or safely update a repository's AGENTS.md from observed codebase facts, using first-principles reasoning to define scope, commands, conventions, and change-safety rules. Use for code repositories; do not use for ordinary feature implementation or generic documentation.
metadata:
  short-description: Generate evidence-based AGENTS.md for code repositories
---

# Agent MD Initializer

Create a small, useful instruction contract for coding agents at the repository root. The contract must be derived from the repository's observable behavior, not from guesses or generic boilerplate.

## Operating contract

- Treat the repository as a system: identify its purpose, boundaries, inputs/outputs, invariants, operators, and feedback loops before writing rules.
- Prefer evidence in this order: existing agent instructions and contributor docs, build/CI configuration, package manifests and scripts, source layout and tests, then conventional defaults. Mark anything inferred as an assumption.
- Preserve existing `AGENTS.md`, `agent.md`, and nested instruction files. Read them first; never silently replace them. Merge only additive or explicitly requested changes, retaining local (deeper-directory) precedence.
- The canonical filename is `AGENTS.md` because common coding-agent runtimes discover it. If the user explicitly requires lowercase `agent.md`, write that filename instead and state the compatibility trade-off.
- Keep the generated file concise and operational. Every directive should answer a real question an agent will face: where to work, how to run checks, what must not change, and how to validate completion.
- Never invent commands, services, ports, credentials, architecture, or policy. If a fact cannot be verified, put it under `Assumptions / open questions` with a safe discovery command.

## Workflow

1. **Locate scope.** Find the repository root (VCS marker or strongest project marker), then enumerate applicable instruction files from root to the working path. Do not cross repository boundaries.
2. **Build an evidence map.** Inspect manifests, lockfiles, task scripts, CI workflows, Docker/devcontainer files, top-level directories, and representative tests. For a quick deterministic inventory, run `scripts/inspect_repo.py --path <repo-root>` and treat its JSON as hints to verify, not as truth.
3. **Model first principles.** Record: system purpose; boundary and major components; authoritative commands; quality gates; state/data hazards; and the smallest safe change/verification loop. Separate facts, conventions, and assumptions.
4. **Choose mode.**
   - *Initialize*: create the missing root instruction file from the template in `references/agent-md-template.md`.
   - *Audit*: compare an existing file against observed evidence, reporting stale, unverifiable, conflicting, or missing rules before editing.
   - *Update*: make the smallest patch that fixes the requested gap and refreshes only demonstrably stale facts.
5. **Write for execution.** Include only repository-specific guidance: scope, layout, setup, test/lint/build commands with when-to-use notes, conventions proven by examples, generated-file boundaries, safety constraints, and a completion checklist.
6. **Validate.** Re-read the final file, verify every command you claim (or label it unverified), check instruction precedence, and run the least expensive relevant quality gate. Report files changed, evidence used, assumptions, and checks run.

## Required output shape

Use the section order and decision rules in `references/agent-md-template.md`. Keep sections absent when they have no evidence; an explicit “Not detected” is preferable to fabricated detail. Nested `AGENTS.md` files should contain only deviations from the root contract.

## Safety and idempotence

- Before writing, show whether the target exists and whether it is tracked or generated. Preserve user edits and avoid broad rewrites.
- Do not modify source code, CI, dependencies, or editor settings as part of initialization.
- Running the skill twice with no repository changes should produce no diff.
- If evidence conflicts, report the conflict and choose the least-assumptive safe instruction; do not resolve it by preference.
