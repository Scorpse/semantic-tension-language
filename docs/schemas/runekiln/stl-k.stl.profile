# Canonical Runekiln STL profile (STL-K) v0.1.
profile STL_K v0.1 {
    include: ["../agent.stl.profile", runekiln]
    apply: [stl-k-envelope, stl-k-transport, stl-k-requirements, stl-k-memory, stl-k-assessment]
}
