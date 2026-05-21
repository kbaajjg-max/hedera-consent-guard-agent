from hedera_consent_guard import ConsentDecision, ConsentPolicy
from hedera_consent_guard.hedera_adapter import planned_agent_kit_plugins


def test_read_only_balance_query_is_allowed() -> None:
    result = ConsentPolicy().evaluate("show my HBAR balance", network="testnet")

    assert result.decision == ConsentDecision.ALLOW_READ_ONLY
    assert "read_only_query" in result.detected_actions


def test_transfer_requires_confirmation() -> None:
    result = ConsentPolicy().evaluate("send 2 HBAR to 0.0.1234", network="testnet")

    assert result.decision == ConsentDecision.REQUIRE_CONFIRMATION
    assert "hbar_transfer" in result.detected_actions


def test_mainnet_is_blocked_by_default() -> None:
    result = ConsentPolicy().evaluate("show my HBAR balance", network="mainnet")

    assert result.decision == ConsentDecision.BLOCK
    assert "mainnet_block" in result.safeguards


def test_confirmed_transfer_still_returns_bytes_path() -> None:
    result = ConsentPolicy().evaluate("transfer 0 HBAR to 0.0.1234", network="testnet", user_confirmed=True)

    assert result.decision == ConsentDecision.REQUIRE_CONFIRMATION
    assert "return_bytes_mode" in result.safeguards


def test_planned_agent_kit_plugins_are_named() -> None:
    assert planned_agent_kit_plugins() == (
        "core_account_query_plugin",
        "core_misc_query_plugin",
        "core_transaction_query_plugin",
        "core_consensus_plugin",
    )
