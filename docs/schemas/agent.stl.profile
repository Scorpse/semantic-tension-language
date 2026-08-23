# Agent-to-agent communication schema family (DRAFT)
# Four lanes over one governed envelope. `legal` is referenced for governance
# cross-links but not bundled (it would force a Law edge on every document).
profile AgentComms v0.3 {
    include: [software-agentcoord, software-build, software-review, software-assess]
}
