"""Parameter and tier selection for Mistral 5 Flash and Mistral 5 Nano."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class MistralTierSpec:
    model_id: str
    total_params_b: float
    active_params_b: float
    context_tokens: int


FLASH_SPEC = MistralTierSpec("mistral-5-flash", 422.0, 24.0, 1_000_000)
NANO_SPEC = MistralTierSpec("mistral-5-nano", 95.0, 6.7, 1_000_000)


def select_mistral5_tier(tier: str = "flash") -> MistralTierSpec:
    return NANO_SPEC if tier.lower() == "nano" else FLASH_SPEC
