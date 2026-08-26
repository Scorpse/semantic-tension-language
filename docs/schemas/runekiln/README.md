# Runekiln STL profile (STL-K)

STL-K is Runekiln's versioned application profile for STL. It does not rename or modify STL Core.

- Canonical profile: `stl-k`
- Version: `stl-k/0.1`
- Schema namespace: `runekiln`
- Suggested media type: `application/vnd.runekiln.stl`
- Friendly UI projection: **Runes**

`stl-k.stl.profile` composes the four existing agent-communication lanes, the `runekiln` application namespace, and one shared envelope. Agent-comms rules remain owned by their original schemas.

## KDY compatibility

`kdy-0.1` was the internal predecessor identifier. The legacy `docs/schemas/kdy/kdy.stl.profile` is an explicit alias to STL-K. Its fixtures remain valid because STL-K 0.1 accepts `profile_version="kdy-0.1"` as a migration value. New documents must emit `profile_version="stl-k/0.1"`; `kdy-0.1` is not a second canonical profile.
