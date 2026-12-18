"""1M multimodal token budget accounting for text + vision inputs."""

TOKENS_PER_IMAGE_TILE = 576


def compute_remaining_tokens(
    prompt_tokens: int,
    image_tiles: int = 0,
    max_window: int = 1_000_000,
    output_reserve: int = 32_768,
) -> int:
    used = max(0, prompt_tokens) + max(0, image_tiles) * TOKENS_PER_IMAGE_TILE + max(0, output_reserve)
    return max(0, max_window - used)
