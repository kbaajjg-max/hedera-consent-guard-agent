from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import re


class ConsentDecision(str, Enum):
    ALLOW_READ_ONLY = "allow_read_only"
    REQUIRE_CONFIRMATION = "require_confirmation"
    BLOCK = "block"


@dataclass(frozen=True)
class PolicyResult:
    decision: ConsentDecision
    reason: str
    detected_actions: tuple[str, ...] = field(default_factory=tuple)
    safeguards: tuple[str, ...] = field(default_factory=tuple)

    @property
    def can_execute(self) -> bool:
        return self.decision == ConsentDecision.ALLOW_READ_ONLY


class ConsentPolicy:
    """Classifies user intent before any Hedera tool is allowed to run."""

    _write_patterns = {
        "hbar_transfer": re.compile(r"\b(send|transfer|pay|airdrop)\b.*\b(hbar|tinybar|token|usdc)\b", re.I),
        "topic_write": re.compile(r"\b(create|update|delete|submit|publish)\b.*\b(topic|hcs|message)\b", re.I),
        "token_write": re.compile(r"\b(create|mint|burn|associate|dissociate|freeze|wipe)\b.*\b(token|nft|hts)\b", re.I),
        "account_write": re.compile(r"\b(create|update|delete)\b.*\b(account|allowance|key)\b", re.I),
        "contract_write": re.compile(r"\b(deploy|call|execute)\b.*\b(contract|evm|solidity)\b", re.I),
    }
    _read_patterns = re.compile(r"\b(balance|query|read|show|get|list|inspect|explain|estimate)\b", re.I)
    _amount_pattern = re.compile(r"\b(\d+(?:\.\d+)?)\s*(hbar|tinybar|usdc|token)\b", re.I)

    def __init__(self, max_hbar_without_review: float = 0.0, allow_mainnet: bool = False) -> None:
        self.max_hbar_without_review = max_hbar_without_review
        self.allow_mainnet = allow_mainnet

    def evaluate(
        self,
        prompt: str,
        *,
        network: str = "testnet",
        user_confirmed: bool = False,
    ) -> PolicyResult:
        normalized_network = network.lower().strip()
        detected = tuple(name for name, pattern in self._write_patterns.items() if pattern.search(prompt))

        if normalized_network == "mainnet" and not self.allow_mainnet:
            return PolicyResult(
                decision=ConsentDecision.BLOCK,
                reason="Mainnet execution is disabled in this demo unless the operator explicitly enables it.",
                detected_actions=detected,
                safeguards=("mainnet_block", "no_private_key_logging", "human_confirmation_required"),
            )

        if detected:
            if not user_confirmed:
                return PolicyResult(
                    decision=ConsentDecision.REQUIRE_CONFIRMATION,
                    reason="The request can change Hedera state or move value, so the agent must stop for human consent.",
                    detected_actions=detected,
                    safeguards=("dry_run_first", "explicit_human_confirmation", "transaction_summary_before_execution"),
                )

            if self._exceeds_amount_limit(prompt):
                return PolicyResult(
                    decision=ConsentDecision.BLOCK,
                    reason="The requested amount exceeds the demo's automatic execution limit.",
                    detected_actions=detected,
                    safeguards=("amount_cap", "manual_review_required"),
                )

            return PolicyResult(
                decision=ConsentDecision.REQUIRE_CONFIRMATION,
                reason="Human confirmation was supplied; production mode would now return transaction bytes for wallet signing.",
                detected_actions=detected,
                safeguards=("return_bytes_mode", "wallet_signature_outside_agent"),
            )

        if self._read_patterns.search(prompt):
            return PolicyResult(
                decision=ConsentDecision.ALLOW_READ_ONLY,
                reason="Read-only Hedera queries are safe to route directly to Agent Kit tools.",
                detected_actions=("read_only_query",),
                safeguards=("no_state_change", "no_value_transfer"),
            )

        return PolicyResult(
            decision=ConsentDecision.REQUIRE_CONFIRMATION,
            reason="Intent is ambiguous, so the agent asks a human to classify it before using Hedera tools.",
            detected_actions=("ambiguous_intent",),
            safeguards=("clarify_before_tool_use",),
        )

    def _exceeds_amount_limit(self, prompt: str) -> bool:
        for match in self._amount_pattern.finditer(prompt):
            amount = float(match.group(1))
            unit = match.group(2).lower()
            if unit == "hbar" and amount > self.max_hbar_without_review:
                return True
        return False
