from __future__ import annotations

import argparse

from .agent import ConsentGuardAgent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the Hedera Consent Guard Agent.")
    parser.add_argument("prompt", nargs="*", help="Natural-language request to classify.")
    parser.add_argument("--network", default="testnet", choices=["testnet", "mainnet"], help="Hedera network.")
    parser.add_argument("--confirmed", action="store_true", help="Simulate explicit human confirmation.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    prompt = " ".join(args.prompt).strip() or "show my HBAR balance"
    response = ConsentGuardAgent().run(prompt, network=args.network, user_confirmed=args.confirmed)
    print(response.to_json())


if __name__ == "__main__":
    main()
