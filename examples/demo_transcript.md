# Demo Transcript

## Read-only query

```bash
hedera-consent-guard show my HBAR balance
```

Expected result: the agent allows read-only routing to Hedera Agent Kit query tools.

## Value-moving request

```bash
hedera-consent-guard send 2 HBAR to 0.0.1234
```

Expected result: the agent stops and requires explicit human confirmation before any Hedera write tool can run.

## Mainnet guardrail

```bash
hedera-consent-guard --network mainnet show my HBAR balance
```

Expected result: the agent blocks mainnet use by default for the bounty demo.
