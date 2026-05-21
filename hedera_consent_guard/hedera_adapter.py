from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ToolkitStatus:
    available: bool
    package: str
    mode: str
    detail: str
    return_bytes_supported: bool = False


def detect_hedera_agent_kit() -> ToolkitStatus:
    """Detect whether the Hedera Agent Kit Python package is installed."""

    try:
        from hedera_agent_kit.plugins import (  # type: ignore  # noqa: F401
            core_account_query_plugin,
            core_consensus_plugin,
            core_misc_query_plugin,
            core_transaction_query_plugin,
        )
        from hedera_agent_kit.shared.configuration import AgentMode  # type: ignore
    except Exception as exc:  # pragma: no cover - exact import failure depends on env
        return ToolkitStatus(
            available=False,
            package="hedera-agent-kit",
            mode="dry-run",
            detail=f"Hedera Agent Kit is not importable yet: {exc}",
        )

    return ToolkitStatus(
        available=True,
        package="hedera-agent-kit",
        mode="agent-kit-ready",
        detail="Hedera Agent Kit plugins are importable. Configure ACCOUNT_ID and PRIVATE_KEY to enable live testnet tooling.",
        return_bytes_supported=hasattr(AgentMode, "RETURN_BYTES"),
    )


def planned_agent_kit_plugins() -> tuple[str, ...]:
    """Plugins this project is designed to load when credentials are configured."""

    return (
        "core_account_query_plugin",
        "core_misc_query_plugin",
        "core_transaction_query_plugin",
        "core_consensus_plugin",
    )
