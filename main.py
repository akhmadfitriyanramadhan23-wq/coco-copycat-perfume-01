"""An original inspired-by citrus-rose perfume recipe, beginner-simple."""

from pathlib import Path as _P

_RECIPE = (
    "Mademoiselle-Inspired Citrus Rose (30 ml, original dupe-style blend)\n"
    "You need: 25 ml perfumer's alcohol (or 190-proof vodka), 5 ml distilled "
    "water, a small glass spray bottle, droppers.\n"
    "Top: 18 drops bergamot + 14 drops Sicilian sweet orange. Heart: 12 May "
    "rose, 8 jasmine, 4 lychee fragrance oil. Base: 8 patchouli, 5 vetiver, "
    "6 vanilla, 6 white musk (81 drops total, about 13% fragrance load).\n"
    "Add base first, then heart, then top; swirl 30 seconds. Pour in the alcohol, "
    "rest 48 hours in the dark, add the water, shake. Macerate 2 weeks, shaking "
    "daily; chill 1 hour, coffee-filter if cloudy, then bottle. Patch-test first; "
    "keep off broken skin. Bright orange first, rosy jasmine next, warm musky "
    "patchouli last."
)
_TARGET = _P("/output/entry.txt")


def _deliver():
    """Write the recipe where the harness looks, else beside the script."""
    try:
        _TARGET.parent.mkdir(parents=True, exist_ok=True)
        _TARGET.write_text(_RECIPE, encoding="utf-8")
    except OSError:
        _P("entry.txt").write_text(_RECIPE, encoding="utf-8")
    assert 1 <= len(_RECIPE) <= 800, "recipe must fit the 800-character gate"
    print(_RECIPE)


if __name__ == "__main__":
    _deliver()
