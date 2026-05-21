# Hedera AI Agent Bounty Submission Fields

Project name:

Hedera Consent Guard Agent

Project description:

A consent-first Hedera Agent Kit wrapper that allows safe read-only queries while stopping transfers, token writes, HCS writes, and mainnet actions behind a human confirmation gate.

Project summary:

Hedera Consent Guard Agent is a Week 1 "Fun Basic Hedera Agent" submission focused on safe agent behavior. It evaluates user intent before any Hedera tool call runs, routes read-only requests to Agent Kit query plugins, and blocks or pauses value-moving requests until explicit human approval.

The demo uses the Hedera Agent Kit Python package and imports core account, misc, transaction, and consensus query plugins. It also verifies that `AgentMode.RETURN_BYTES` exists, making it suitable for a production flow where the agent prepares a transaction plan or bytes while the user's wallet performs signing outside the agent.

The repository includes a CLI, policy layer, Agent Kit adapter, tests, a dry-run demo transcript, and a feedback issue for improving Hedera Agent Kit documentation around consent-first `RETURN_BYTES` examples.

GitHub repository URL:

https://github.com/kbaajjg-max/hedera-consent-guard-agent

Demo or social-media URL:

https://github.com/kbaajjg-max/hedera-consent-guard-agent/blob/main/examples/demo_transcript.md

Implementation details:

The project integrates `hedera-agent-kit>=3.4.2` through a Python adapter that imports `core_account_query_plugin`, `core_misc_query_plugin`, `core_transaction_query_plugin`, `core_consensus_plugin`, and `AgentMode.RETURN_BYTES`. Before using Hedera tools, `ConsentPolicy` classifies the user's natural-language prompt. Read-only requests are allowed. Transfers, token writes, HCS writes, account updates, contract execution, and ambiguous prompts require explicit human confirmation. Mainnet execution is blocked by default. The tested CLI demonstrates balance-query allowance, transfer gating, and default mainnet blocking.

Feedback link:

https://github.com/hashgraph/hedera-agent-kit-py/issues/313

Required user-only fields:

- First name
- Last name
- Country of residence
- Email address
- HBAR-compatible payout wallet address
- Terms and conditions checkbox
