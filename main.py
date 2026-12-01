"""Write one short pitch for the 1 kg high-protein pizza to entry.txt.

Stdlib only. The output directory follows the MAKEFUN_OUTPUT_DIR
convention (defaulting to /output), as documented by the kit.
"""

import os

PITCH = (
    "One kilo of pizza, 130 grams of protein, zero compromise: this 1 kg "
    "high-protein pizza starts with a two-ingredient crust \u2014 250 g Greek "
    "yoghurt kneaded into 200 g self-raising flour, no yeast, no waiting "
    "\u2014 that bakes up soft inside and crisp at the edges. Ladle on 100 g "
    "of garlicky tomato passata, blanket it with 200 g of low-fat mozzarella "
    "that melts into golden pools, then crown it with 150 g of sliced "
    "chicken breast, peppers and mushrooms. Fifteen minutes in a hot home "
    "oven at 220\u00b0C and it is on the table: real pizza, real protein, "
    "made tonight."
)


def main() -> None:
    # Gate check, mirroring the competition's own rule: UTF-8 text of
    # 1 to 600 characters, not only whitespace.
    if not (1 <= len(PITCH) <= 600) or not PITCH.strip():
        raise ValueError(
            "pitch must be 1-600 non-whitespace characters, got "
            f"{len(PITCH)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
