"""Entry for make.fun: The Product Photo Prompt Formula.

Writes one reusable fill-in product-photo prompt formula plus one
filled example, under 120 words and 780 characters, to
/output/entry.txt.
"""

import os

ENTRY = (
    "FORMULA: Studio photo of [product + material/color], "
    "[angle: 45-degree hero / flat lay / in-hand], on [seamless "
    "background color], [lighting: softbox left + rim light], "
    "[surface/props: one, subtle], [lens: 85mm, f/8], sharp label "
    "text, true colors, gentle shadow, e-commerce listing style, "
    "no hands, no watermark.\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug, 45-degree "
    "hero angle, on warm ivory seamless background, softbox left + "
    "rim light, on light oak surface with coffee beans, 85mm f/8, "
    "sharp glaze detail, true colors, gentle shadow, e-commerce "
    "listing style, no hands, no watermark."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
