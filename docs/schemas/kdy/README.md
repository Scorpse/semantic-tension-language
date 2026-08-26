# KDY compatibility alias

KDY was Runekiln's internal codename. The canonical application profile is now [STL-K](../runekiln/README.md).

## Migration

`kdy.stl.profile` is an explicit compatibility alias. Existing `profile_version="kdy-0.1"` documents validate during migration; all newly emitted documents use `profile_version="stl-k/0.1"`.

`kdy-envelope.stl.schema` is retained only as the historical Task 1 artifact. Canonical validation is defined under `docs/schemas/runekiln/`; there are not two canonical profiles.
