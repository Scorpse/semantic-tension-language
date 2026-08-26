# KDY STL Profile

`kdy.stl.profile` is the versioned application profile for KDY procedural events. It does not alter STL Core.

## Version 0.1

The profile includes `agent.stl.profile`, preserving its `Coord`, `Build`, `Review`, and `Assess` rules, then applies `kdy-envelope.stl.schema` to every routed statement. Lane rules therefore remain owned by agent-comms and are not copied into KDY.

Every event requires stable event and correlation identifiers, an action and outcome, authorship and time, provenance and calibrated confidence, visibility and sensitivity classifications, and `profile_version="kdy-0.1"`.

Canonical confidence values are `1.0`, `0.95`, `0.8`, `0.5`, `0.2`, and `0.01`. `1.0` remains reserved for analytic certainty under the agent-comms policy.

Visibility values are `procedural`, `human_summary`, and `public`. Sensitivity values are `public`, `internal`, `confidential`, and `secret`.

## Compatibility

- Requires STL-TOOLS with nested profile includes and globally applied schemas.
- Existing agent-comms profiles and fixtures remain valid independently.
- KDY consumers must pin the profile version and reject unsupported values.
- Later additive KDY schemas compose with this profile; incompatible envelope changes require a new KDY profile version.
