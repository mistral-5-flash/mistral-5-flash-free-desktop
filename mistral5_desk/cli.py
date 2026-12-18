"""CLI diagnostics for Mistral 5 Flash & Mistral 5 Nano desktop workspace."""

import argparse
import json
from .context_1m import compute_remaining_tokens
from .moe_router import select_mistral5_tier
from .nemotron_bridge import resolve_inference_endpoint


def build_report(tier: str = "flash", offline: bool = False) -> dict:
    spec = select_mistral5_tier(tier)
    return {
        "model_id": spec.model_id,
        "total_params_b": spec.total_params_b,
        "active_params_b": spec.active_params_b,
        "context_tokens": spec.context_tokens,
        "remaining_after_sample": compute_remaining_tokens(prompt_tokens=18_400, image_tiles=6),
        "endpoint": resolve_inference_endpoint(offline=offline),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mistral5-desk", description="Mistral 5 Flash CLI")
    parser.add_argument("command", nargs="?", default="status", choices=["status"])
    parser.add_argument("--tier", default="flash", choices=["flash", "nano"])
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args(argv)
    print(json.dumps(build_report(tier=args.tier, offline=args.offline), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
