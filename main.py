import os

ENTRY = """Good Girl, Inspired — Kitchen Perfume (10g; inspired-by, not an exact dupe)
You need cosmetic-grade fragrance oils/absolutes, a 0.01g scale, gloves, clean 15ml glass spray bottle.
Weigh: almond 0.20g, coffee 0.25g, tuberose 0.35g, jasmine sambac 0.30g, tonka bean 0.15g, cacao 0.10g, vanilla 0.15g, perfumer's alcohol 8.50g. Total 10.00g, 15% scent.
Why: sweet almond opens; tuberose + jasmine sambac make the bright floral heart; coffee + cacao give the dark middle; tonka + vanilla form the soft sweet base.
Mix in order: tonka, cacao, vanilla first; then tuberose, jasmine; then coffee, almond. Add half the alcohol, swirl till clear, add the rest, cap, shake 30 seconds. No heat: alcohol is flammable.
Macerate/cure 14 days cool and dark, labelled with the date; shake gently daily in week one. Still sharp? Rest 7 more days.
Safety: patch-test one spray inside the elbow, wait 24 hours, stop if red/itchy. Avoid eyes, broken skin, children; wash hands after."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
