# AGENTS.md template and schema

Use this outline for a new root file. Replace bracketed text, remove empty sections, and keep citations as relative paths or commands in backticks.

```markdown
# Repository Agent Guide

## Scope and purpose
- [What this repository does; root and nested-instruction precedence.]

## System map
- Entry points: [verified paths]
- Components/data flow: [verified short map]
- External boundaries: [verified services, APIs, stores, or “Not detected”]

## Working agreement
- Work from: [root path and important subdirectories]
- Generated/vendor files: [verified boundaries]
- Conventions: [only repeated, evidenced patterns]

## Commands and quality gates
| Goal | Command | When / evidence |
|---|---|---|
| Setup | `[command]` | [manifest/docs evidence] |
| Format/lint | `[command]` | [config/CI evidence] |
| Test | `[command]` | [test config/CI evidence] |
| Build/type-check | `[command]` | [manifest/CI evidence] |

## Change and safety rules
- [Compatibility, schema/migration, secret, or data-loss constraints with evidence.]
- [Files or directories requiring extra care; do not claim production impact without evidence.]

## Completion checklist
- [ ] Targeted checks for changed areas pass.
- [ ] Relevant broader gate passes, or the limitation is reported.
- [ ] Generated artifacts and instruction precedence were respected.

## Assumptions / open questions
- [Only unresolved items; include a discovery command or owner if known.]
```

### Schema decisions

- “Commands” must contain executable commands found in the repository, not generic suggestions. Include platform variants only when both are documented or already present.
- “System map” is a compact orientation aid, not a restatement of every directory.
- Safety rules must describe a concrete hazard and a bounded action. Avoid blanket prohibitions that block routine work.
- Keep root guidance stable; put team- or subtree-specific exceptions in the nearest nested file.
