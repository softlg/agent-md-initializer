# First-principles lens

Use this as a reasoning aid, not as text to copy into every `AGENTS.md`.

## Reduce the repository to a system contract

1. **Purpose** — What user or operator outcome does this code produce?
2. **Boundary** — Which directories, services, data stores, and external systems are in scope? What is explicitly out of scope?
3. **Inputs and outputs** — What enters through APIs, jobs, files, queues, or CLI commands, and what observable artifacts leave the system?
4. **Invariants** — Which behaviors must remain true (types, schemas, compatibility, security, idempotence, ordering, or latency)? Cite the source that establishes each one.
5. **Feedback loop** — What is the cheapest trustworthy loop from change to evidence (format → unit test → integration test → build → targeted manual check)?
6. **Failure containment** — Which actions can destroy data, publish artifacts, alter migrations, or affect production? State the smallest safe boundary and required confirmation.

## Classify every proposed rule

- **Fact:** directly observed and reproducible (for example, a package script or CI job).
- **Convention:** repeated pattern in code or docs, useful but not an absolute invariant.
- **Assumption:** plausible but unverified; pair it with a discovery step or leave it out.

Rules in the generated file should be facts or clearly labeled conventions. Assumptions belong in a short open-questions section and must never masquerade as commands.

## Quality test

An instruction earns a place only if an agent can act on it, its source can be pointed to, and violating it would create a meaningful risk or wasted work. Delete generic advice such as “write clean code” unless the repository defines a measurable interpretation.
