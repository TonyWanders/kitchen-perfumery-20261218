import os

TEXT = (
    "Inspired-by Black Opium, not the real formula. Makes 30.0g.\n"
    "Weigh on a 0.1g scale: perfumer's alcohol 24.0g; vanillin 1.5g; "
    "coffee absolute 1.0g; jasmine absolute 0.8g; orange blossom absolute "
    "0.7g; pear accord 0.6g; pink pepper CO2 extract 0.3g; patchouli oil "
    "0.7g; cedarwood oil 0.4g. Fragrance total 6.0g, so 20% strength. "
    "Coffee and vanilla lead, white flowers soften, pear and pink pepper "
    "lift the top.\n"
    "Put alcohol in a clean dark glass bottle. Add vanillin first and "
    "shake until dissolved. Add coffee, jasmine and orange blossom, then "
    "pear and pink pepper, then patchouli and cedar. Cap and shake 1 minute.\n"
    "Macerate 3 weeks in a cool dark place, shaking daily for the first "
    "week. If cloudy, rest 2 days and pour through a coffee filter.\n"
    "Patch test: dab a little inside the elbow, wait 24 hours, and do not "
    "use if red or itchy. Flammable: keep from flame, eyes, children and "
    "broken skin. External use only."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
