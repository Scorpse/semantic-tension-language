# Agent-to-Agent Communication Profiles (DRAFT)

Four community profiles over one governed envelope, so the STL agents write to each other
stays bounded — plain, concise, exact — and consumers route by field, never by substring.
Every verb agents emitted in the field maps to one closed canonical `action` in one lane
(`agent-action-aliases.json`); pass/fail lives on `outcome`, never fused into the verb.

| Profile | Namespace | Covers | Canonical verbs |
|---|---|---|---|
| `software-agentcoord` | `Coord` | ownership, human loop, sequencing, routing, lane reports | claim, release, reclaim, acknowledge, handoff, question, block, unblock, promote, sequence, route, select, decide, defer, request, authorize, report, cleanup, no_change |
| `software-build` | `Build` | coding: implement/change/test/build/deploy/migrate | implement, change, refactor, fix, resolve, test, build, deploy, migrate, revert, document, commit |
| `software-review` | `Review` | gates, QA, independence, merges, patches | gate, check, validate, verify, merge, independence, patch, bounce, correct, accept, review_pending |
| `software-assess` | `Assess` | findings, evidence, invariants, risks, deps (epistemic) | finding, require, evidence, prove, invariant, constraint, limitation, risk, observe, learn, contradiction, depends_on, supersede, scope |

The full observed-verb → canonical map (all 108 field verbs, junk deleted) is
[`agent-action-aliases.json`](agent-action-aliases.json), consumed by `stl migrate` to rewrite
legacy traffic and as the source of truth for the four action enums above.

Grounded in a field report of live multi-agent STL traffic (scos-lab
[discussion #8](https://github.com/scos-lab/semantic-tension-language/discussions/8)):
agents converged on a shared operational envelope but sprawled everywhere the schema left
open (108 `kind` verbs [^scrape], `status` doing three jobs, no `outcome`, confidence pinned at 1.0).

[^scrape]: The original field report (Discussion #8) tabulated **45 distinct `kind` values** from
its 543-statement sample. The **108** here is from the later, larger **1,039-statement re-scrape**
of the same project (≈627 distinct `source→target+kind` edges across 21 work items). Both counts
are correct for their sample; 108 > 45 reflects the wider scrape, not a contradiction.

## The governed envelope (both profiles)

**Required on every edge:** `action` (closed enum), `priority` (int 0–3, scheduling),
`confidence` (float), `provenance` (`verified|reported|claimed|inferred`), `source`
(URL / path / `git://…@sha` / `kumidai://…` / `sha256:` — never `"memory"`), `author`,
`timestamp` (ISO-8601 UTC).

**Optional, governed:** `outcome` (`pass|fail|warn|skip|blocked|pending|no_change` — the one
machine-decision axis), `status` (free-text detail, never authoritative), `severity`
(risk, findings only), `about_phase` (see below), `certainty`, `obligation`
(`must|should|may`), `owner`/`notify`/`verifier`/`claimant` (identities), `run_id`,
`work_item`, `command`/`result`, `note`/`detail`.

## Design decisions (from the review + the maintainer's answers on #8)

- **Verb de-fused from outcome.** The speech-act is `action`; pass/fail is `outcome`.
  Never `action="gate_pass"` — write `action="gate", outcome="pass"`. This is what
  collapses the 108-verb sprawl and removes the substring hazard.
- **`kind` → `action` / `is_a`.** Per the maintainer: event verbs are `action`,
  categories are `is_a`; no bespoke `kind` field.
- **Confidence calibration.** Continuous `float(0.0,1.0)`; the six canonical levels
  (`1.0`/`0.95`/`0.8`/`0.5`/`0.2`/`0.01`) are the authoring target. `1.0` is analytic-only;
  any empirical / `reported` / `claimed` / `inferred` claim caps at `0.95`; never default a
  missing value to `1.0`. (The cap is DEFERRED to the engine branch; documented here now.)
- **`about_phase`, not `phase`.** An agent edge may carry lifecycle *as a claim*
  (`provenance="reported"`), never as a state transition — the authoritative lifecycle is
  system-owned (Board-as-Spec two planes). The field is named `about_phase` so an agent can
  never appear to move an item.
- **`validate` vs `verify`.** Two verbs: `validate` = self-check, `verify` = independent.
  Independence is made checkable by recording `verifier` and `claimant`; a validator can test
  `verifier != claimant` (Eval-Verdict V1/V3).
- **Identity registry is external.** `author`/`owner`/`verifier`/`claimant` values resolve
  against a deployment-local registry at validation time (a resolver hook), never a hardcoded
  list inside the profile — so the profile stays upstreamable.
- **Namespaced nodes.** `Coord:` / `Review:` namespaces keep node types from colliding with
  the `software-*` family in composite validation.
- **Two urgency axes.** `priority` = scheduling (who acts first); `severity` = risk (how bad
  if unhandled). Both governed, distinct.

## Cross-references (do not duplicate)

- `claim` / `release` / `handoff` / `owner` / `notify` / `obligation` mirror
  **Board-as-Spec** §6 cross-board semantics (relay-with-authorization, help requests,
  parent propagation) and the **Intent Contract** notification tier — reference, don't restate.
- `outcome` / `provenance` / `confidence` / `certainty` come from the **Eval-Verdict
  Vocabulary**; the six-level confidence scale is defined there and in STL Operational
  Protocol §5.2.

## Enforcement status

Enforced (stl-parser >= 1.10.2): closed `action`/`outcome`/`provenance`/`severity`/
`obligation`/`about_phase` enums, anchor namespace + name-prefix patterns, `source` shape,
statement counts.

Enforced (stl-parser >= 1.11.0): **cross-statement `require {}` gates** + `resolvers=` hook.
`software-build` gates a `deploy` on a `test` with `outcome="pass"` (mechanical — you don't
deploy untested code); unsatisfiable ⇒ **E612**. The `require` primitive also supports
independence (`verifier != claimant`) and identity resolution via a host-supplied registry
(`validate_against_profiles(doc, profiles, resolvers={"identity": fn})`), for deployments that run
a pre-merge gate. **`software-review` (v0.4) does NOT gate merge on a separate `verify`** — it tracks
the one-pass reviewer-merges model where independence is by *authorship* (merge author ≠ work
author), enforced by the host rule, not the schema. (An earlier v0.2/v0.3 carried a merge→verify
gate; it was removed when the deployment retired its separate SPECIALIST-QA step.)

Also available (stl-parser >= 1.11.0-fork): **action-keyed edge rules** (`edge{ source/action/target }`)
for per-edge node-typing — not yet wired into these draft profiles (they'd pin the fork engine).

Still deferred:
1. **confidence cap** (`1.0` analytic-only / empirical ≤ `0.95`);
2. closed modifier sets (reject unknown keys) with a warn-then-enforce sunset.

**These profiles are drafts** for review on discussion #8 — not yet a released standard.
