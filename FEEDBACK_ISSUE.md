# Feedback: add a consent-first Return Bytes quickstart path

While building a Week 1 bounty agent, I found that the Python quickstart explains `AUTONOMOUS` mode clearly and mentions `RETURN_BYTES`, but the fastest safe path for new builders would be a tiny consent-first example.

Suggestion:

- Add a short "human-in-the-loop starter" section near the Python quickstart.
- Show a minimal policy check before any transfer, token, topic, or contract write tool is called.
- Demonstrate `RETURN_BYTES` as the default path for value-moving operations, so the wallet signature remains outside the agent.
- Include one testable example where a read-only balance query is allowed and an HBAR transfer is blocked until explicit confirmation.

This would help new bounty participants satisfy the safety rule that agents must not move or risk user funds without explicit consent.
