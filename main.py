"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt. The gate allows 1 to 780 characters; the
brief caps the entry under 120 words. The judge weighs, in order:
a real fill-in template plus filled example, every photographic
decision locked as a slot (lighting, background, camera angle,
lens, style), reusability with one or two word swaps, an example
scene that could actually be shot, and plain compact wording a
seller could paste into an image tool today.

Design choices, drafted then cut against that order:
- Every slot carries its default inside the brackets
  ([angle: eye-level/45°], [lens: 85mm], [style: clean minimal
  premium]) so a seller who changes nothing still gets a complete
  studio setup, and swapping a product means touching only the
  product, surface, background and lighting slots.
- The fixed spine (80% of frame, fill card opposite, soft shadow,
  f/8, tack-sharp label/texture, true colors, square crop, and the
  no-hands/props/text/watermark/clutter tail) locks composition,
  depth of field and the usual e-commerce failure modes that a
  bare template leaves to chance.
- The example mirrors the formula phrase for phrase with every
  slot resolved (matte sage ceramic mug, pale oak, warm-white,
  upper-left softbox, eye-level), proving the template resolves
  into a shootable scene and showing exactly what a filled-in
  version looks like.
- 107 words and 776 characters: inside both caps with the
  photographic decisions stated once, no length for its own sake.
"""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [product+material/color], "
    "centered hero shot filling 80% of frame on [surface], seamless "
    "[background] backdrop, [lighting: softbox direction] + white "
    "fill card opposite, soft shadow beneath, camera at [angle: "
    "eye-level/45°], [lens: 85mm] f/8, tack-sharp label/texture, "
    "true colors, [style: clean minimal premium], square crop; no "
    "hands, props, text, watermark, clutter. EXAMPLE: Studio "
    "e-commerce photo of matte sage ceramic mug, centered hero shot "
    "filling 80% of frame on pale oak, seamless warm-white backdrop, "
    "upper-left softbox + white fill card opposite, soft shadow "
    "beneath, camera at eye-level, 85mm lens f/8, tack-sharp glaze "
    "texture, true colors, clean minimal premium style, square "
    "crop; no hands, props, text, watermark, clutter."
)


def main() -> None:
    # Gate guards: 1-780 characters, under 120 words, not blank,
    # single spaces. Checked here so a future edit to ENTRY fails
    # loudly at build time instead of silently at the scorer.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert "  " not in ENTRY
    # Structure guards: both halves present, and every photographic
    # decision the brief names still appears as a bracketed slot in
    # the formula half, so an edit cannot quietly drop one.
    formula, _, example = ENTRY.partition(" EXAMPLE: ")
    assert formula.startswith("FORMULA: ") and example
    for slot in ("[product", "[surface]", "[background]",
                 "[lighting:", "[angle:", "[lens:", "[style:"):
        assert slot in formula, slot
    assert "[" not in example and "]" not in example
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
