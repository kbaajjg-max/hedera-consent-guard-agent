from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json

from .hedera_adapter import detect_hedera_agent_kit, planned_agent_kit_plugins
from .policy import ConsentPolicy


@dataclass(frozen=True)
class AgentResponse:
    prompt: str
    network: str
    decision: str
    reason: str
    hedera_agent_kit: str
    planned_plugins: tuple[str, ...]
    next_step: str
    safeguards: tuple[str, ...]
    created_at: str

    def to_json(self) -> str:
        return json.dumps(self.__dict__, indent=2, sort_keys=True)


class ConsentGuardAgent:
    """A small Hedera Agent Kit wrapper that always evaluates consent first."""

    def __init__(self, policy: ConsentPolicy | None = None) -> None:
        self.policy = policy or ConsentPolicy()

    def run(self, prompt: str, *, network: str = "testnet", user_confirmed: bool = False) -> AgentResponse:
        policy_result = self.policy.evaluate(prompt, network=network, user_confirmed=user_confirmed)
        kit_status = detect_hedera_agent_kit()

        if policy_result.can_execute:
            next_step = "Route to Hedera Agent Kit query tools. No transaction signing is needed."
        elif policy_result.decision.value == "require_confirmation":
            next_step = "Show the transaction or tool plan to the user and wait for explicit approval."
        else:
            next_step = "Stop. Do not call Hedera write tools."

        return AgentResponse(
            prompt=prompt,
            network=network,
            decision=policy_result.decision.value,
            reason=policy_result.reason,
            hedera_agent_kit=kit_status.detail,
            planned_plugins=planned_agent_kit_plugins(),
            next_step=next_step,
            safeguards=policy_result.safeguards,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
