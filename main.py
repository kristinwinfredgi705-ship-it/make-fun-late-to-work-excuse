"""Write the one-line late-to-work excuse for the make.fun bounty.

The bounty asks for the single funniest one-line excuse for being late
to work, at most 160 characters, judged head-to-head by an AI judge.

The excuse is built in three beats so the joke lands in one breath:

1. The apology and the culprit: a toddler has hidden a shoe in the
   fridge, a specific domestic disaster no traffic report can match.
2. The escalation: recovering it is not free -- it costs a cookie,
   paid to a negotiator who knows exactly what she holds.
3. The payoff, saved for the last words: yesterday's shoe was beside
   it in the fridge, so this was never a one-off. The ransom has
   quietly become a subscription, and it renews every morning.

That final turn is the whole entry: it reframes a single late start
as a recurring charge the parent never agreed to, which is both the
reveal and the reason tomorrow will not be any better.
"""

import os

# Beat one: the apology, the culprit and the absurd hiding place.
SETUP = "Sorry I'm late: my toddler hid my shoe in the fridge, "

# Beat two: the ransom demand, settled in cookies.
RANSOM = "charged me a cookie to reveal it, "

# Beat three: the payoff. Yesterday's shoe beside it turns a one-off
# ransom into a subscription that renews every morning.
PAYOFF = "and yesterday's was beside it \u2014 the ransom is a subscription now."

EXCUSE = SETUP + RANSOM + PAYOFF

# The brief caps the excuse at 160 characters on a single line.
MAX_CHARACTERS = 160


def check(excuse: str) -> str:
    """Return the excuse unchanged if it obeys the brief, else raise.

    The checks mirror the bounty rules: one line only, no leading or
    trailing padding, no tabs, valid plain text, and a length between
    one character and the 160-character cap.
    """
    if not excuse:
        raise ValueError("the excuse must not be empty")
    if excuse != excuse.strip():
        raise ValueError("the excuse must not have padding at either end")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("the excuse must be a single line")
    if "\t" in excuse:
        raise ValueError("the excuse must not contain tabs")
    if "  " in excuse:
        raise ValueError("the excuse must use single spaces")
    if len(excuse) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(excuse)} characters, over the "
            f"{MAX_CHARACTERS}-character cap"
        )
    excuse.encode("utf-8")
    return excuse


def main() -> None:
    """Write the excuse to /output/entry.txt, creating /output if needed."""
    excuse = check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(excuse + "\n")


if __name__ == "__main__":
    main()
