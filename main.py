"""Kitchen perfumery entry for the make.fun Good Girl bounty.

The brief asks for an inspired-by recipe built only from the
public notes: almond and coffee up top, tuberose with jasmine
sambac in the middle, and tonka, cacao and vanilla underneath.
I scaled it as a 30 g bench batch, roughly one fifth fragrance
oils in perfumer's alcohol, because that size is cheap enough
to repeat and large enough to judge after curing. Every gram
figure, the mixing order, maceration, the cure window and the
patch-test warning all fit inside the 1000-character limit.
Running the file prints the recipe and also drops it into
/output/entry.txt whenever the sandbox offers that folder.
Second pass: kept the safety wording exactly as drafted.
"""
import os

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


def main() -> None:
    """Emit the recipe to the harness file and to stdout."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
