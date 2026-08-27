# STL-K runner profiles

These versioned profiles compose the canonical `stl-k/0.1` profile with the shared runner contract and one runner-family overlay:

- `cli-runner.stl.profile`: executable, structured output, resumability, and signed-in health.
- `api-agent.stl.profile`: provider, model family, tool harness, and budget class.
- `hosted-agent.stl.profile`: webhook, polling, and follow-up support.
- `cloud-environment.stl.profile`: environment class, expiry, cost ceiling, network policy, and cleanup owner.

Credentials are never valid STL modifiers. `connection_ref` carries only an opaque `ref:` identifier resolved by the runtime outside STL.
