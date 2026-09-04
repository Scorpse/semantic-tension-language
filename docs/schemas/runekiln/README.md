# Runekiln STL profile (STL-K)

STL-K is Runekiln's versioned application profile for STL. It does not rename or modify STL Core.

- Canonical profile: `stl-k`
- Version: `stl-k/0.1`
- Schema namespace: `runekiln`
- Suggested media type: `application/vnd.runekiln.stl`
- Friendly UI projection: **Runes**

`stl-k.stl.profile` composes the four existing agent-communication lanes, the `runekiln` application namespace, the shared envelope, and Runekiln's requirement, transport, and project-assessment contracts. Agent-comms rules remain owned by their original schemas.

## Project assessment

`request_assessment` authorizes one named assessor against immutable, hashed project intake evidence. `report_assessment` returns a project-bound `assessment_payload` and cites the request through `authorization_ref` and `assessment_evidence_ref`; assessment is not overloaded onto the historical `capture` action.

## KDY compatibility

`kdy-0.1` was the internal predecessor identifier. The legacy `docs/schemas/kdy/kdy.stl.profile` is an explicit alias to STL-K. Its fixtures remain valid because STL-K 0.1 accepts `profile_version="kdy-0.1"` as a migration value. New documents must emit `profile_version="stl-k/0.1"`; `kdy-0.1` is not a second canonical profile.

## Transport identity

`event_id` identifies the logical event and remains stable across delivery attempts. `delivery_id` identifies one transport attempt and is globally unique within the validated conversation. A duplicate event creation is rejected independently from a duplicate delivery. Replies and lifecycle corrections reference a prior event through `causation_id`; supersession and retraction retain the earlier statement and explicitly declare `history="preserve"`.

## Requirement specifications

Human intent is captured once with an immutable content hash and source reference. Derived requirements cite that capture or a later clarification event. Scope, exclusions, assumptions, constraints, deliverables, acceptance criteria, risks, capabilities, budgets, gates, and unresolved questions remain separate structural statements.

An authorization with `outcome="pass"` is invalid while a priority-zero question is unresolved. Deliverables require matched acceptance criteria, and external, financial, destructive, or privileged capabilities require a matched grant or human gate. Mutation of the captured original intent is forbidden.

## Runner profiles

The shared `stl-k-runner` contract represents runner registration, capability and control advertisements, capacity and authentication-health reports, and run grants. A grant must match both a registered runner and an advertised capability. Connections are opaque `ref:` identifiers; credential-bearing modifiers are prohibited.

The `runners/` directory publishes composed profiles for CLI runners, API agents, hosted agents, and cloud environments. Each profile includes STL-K and applies only the shared runner contract plus its variant-specific fields.
