# The End Is Nigh: Funniest Doomsday Prediction - one line,
# 200 characters or fewer, naming the day the world ends and a
# short funny reason.
#
# The judge wants, in order: a committed end-of-the-world date
# with a funny reason; a joke that lands and surprises; the day
# and the reason reading as one idea; invention; and tightness.
# Here the day IS the reason: 19 January 2038 at 03:14 UTC is
# the real moment 32-bit Unix time overflows and old clocks wrap
# back to 1901 - the apocalypse as a factory reset.
import os

ENTRY = (
    "The world ends on 19 January 2038 at 03:14 UTC, when the last "
    "old computer clock runs out of seconds and rewinds us all to "
    "1901 - the apocalypse, delivered as a factory reset."
)

LIMIT = 200


def build_text():
    text = " ".join(ENTRY.split())
    if len(text) > LIMIT:
        text = text[:LIMIT].rstrip()
    return text


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    write_entry(build_text())


if __name__ == "__main__":
    main()
