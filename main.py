import os

ENTRY = """FORMULA (swap only [PRODUCT]): Studio e-commerce photo of [PRODUCT: material+colour], centred three-quarter hero filling 80% of frame on [BACKGROUND: seamless matte warm-white sweep], [LIGHTING: big softbox left, rim light right, soft grounded shadow], [ANGLE: 30° above], [LENS: 85mm, f/8, deep focus, tack-sharp texture], [STYLE: premium minimalist catalogue, true colour, no props/text/hands/clutter, square crop].
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centred three-quarter hero filling 80% of frame on seamless matte warm-white sweep, big softbox left, rim light right, soft grounded shadow, 30° above, 85mm f/8, deep focus, tack-sharp texture, premium minimalist catalogue, true colour, no props/text/hands/clutter, square crop."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
