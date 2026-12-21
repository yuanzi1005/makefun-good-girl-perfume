# Entry for "Good Girl, Inspired: A Kitchen Perfumery Recipe"
# (make.fun). Running this file emits the recipe text: printed to
# stdout and, when the judging sandbox provides /input or /output,
# also saved as entry.txt.
import os

# The recipe uses only the public Good Girl notes named in the
# brief: almond and coffee on top, tuberose and jasmine sambac in
# the heart, tonka bean, cacao and vanilla in the base. Grams are
# for a small 30 g test batch at roughly 20 percent fragrance oils
# in perfumer's alcohol, with maceration, curing and patch-test
# safety covered inside the 1000-character gate.
# Revised once to keep every gram figure and safety step intact.
# Rebuilt in a fresh session after the competition opened.
ENTRY = (
    "Inspired-by Good Girl, 30 g test batch. Oils: almond 0.6 g, "
    "coffee 0.9 g, tuberose 1.2 g, jasmine sambac 0.9 g, tonka "
    "bean 0.9 g, cacao 0.6 g, vanilla 0.9 g; perfumer's alcohol "
    "24 g. 1) Weigh the oils into a clean glass bottle, heaviest "
    "base notes first, then florals, then almond and coffee. "
    "2) Swirl gently, add the alcohol, cap and shake 10 seconds. "
    "3) Macerate in a cool dark cupboard, shaking once a day for "
    "the first week. 4) Cure 3-4 weeks; the coffee-almond opening "
    "softens as tonka, cacao and vanilla meld. 5) Rest 48 hours, "
    "then spray into a 10 ml atomizer. Safety: patch-test one "
    "spray on the inner elbow and wait 24 hours before wearing; "
    "keep away from eyes, broken skin, children and open flame, "
    "and stop if irritation appears. Not affiliated with the "
    "original brand."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
