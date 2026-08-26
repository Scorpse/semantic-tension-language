# KDY protocol profile v0.1.
# Reuse the four agent-comms lanes and apply one KDY envelope to every event.
profile KDY v0.1 {
    include: ["../agent.stl.profile"]
    apply: [kdy-envelope]
}
