# Hedera Consent Guard Agent

A Week 1 Hedera AI Agent Bounty submission that wraps Hedera Agent Kit usage in a consent-first safety layer.

The agent's job is simple: classify a natural-language Hedera request before any tool call runs. Read-only queries can proceed to Hedera Agent Kit query tools. Value-moving or state-changing requests stop at a human confirmation gate and are designed to use a return-bytes signing flow instead of letting the agent move funds by itself.

## Why This Fits Week 1

- Built for the Hedera AI Agent Bounty Week 1 brief: "Fun Basic Hedera Agent".
- Uses the Hedera Agent Kit Python package as the intended Hedera tool layer.
- Adds a practical safety wrapper for the bounty rule that agents must not endanger user funds.
- Runs locally in dry-run mode without account keys, private keys, wallet signatures, or network spend.

## Safety Model

- Mainnet is blocked by default.
- Transfers, token writes, HCS writes, account updates, and contract execution require explicit confirmation.
- Confirmed write requests still route to a human signing path instead of autonomous fund movement.
- Private keys are never printed or logged.
- Demo mode performs no on-chain transaction.

## Install

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
```

## Demo

Read-only query:

```bash
hedera-consent-guard show my HBAR balance
```

Transfer request:

```bash
hedera-consent-guard send 2 HBAR to 0.0.1234
```

Mainnet guard:

```bash
hedera-consent-guard --network mainnet show my HBAR balance
```

## Hedera Agent Kit Integration

The project declares `hedera-agent-kit>=3.4.2` and imports these Agent Kit plugin objects at runtime:

- `core_account_query_plugin`
- `core_misc_query_plugin`
- `core_transaction_query_plugin`
- `core_consensus_plugin`

Write-capable tools remain behind the policy gate and should return bytes or a transaction plan for external wallet confirmation.

The adapter also checks that `AgentMode.RETURN_BYTES` is present, which is the intended production path for write operations that need external wallet approval.

## Tests

```bash
python -m pytest
```

The tests cover read-only allowance, transfer confirmation, default mainnet blocking, and the return-bytes path for confirmed value-moving requests.
