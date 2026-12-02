"""Funniest One-Line Programmer Horoscope - one line, under 160 characters.

This program carries my entry for the make.fun bounty
'Funniest One-Line Programmer Horoscope' (kiencx), which wants
a single line: a horoscope for a programmer, under 160
characters, judged head to head on how hard it makes a
developer laugh and how far it stays from the stock star-sign
lines and the stock bug jokes.

So the line deliberately contains no bug, no crash and no
mystical planet doing vague things to a codebase. Instead it
borrows the one ritual every programmer actually believes in:
the code review. Today's fortune is suspiciously specific -
your variable naming gets praised in public, the merge lands
before lunch instead of after the third rebase, and the
production incident, when it inevitably arrives, is formally
someone else's problem.

That last clause is the real horoscope energy. Nobody reads a
horoscope for bad news about themselves; they read it for a
cosmic promise that the universe has scheduled its chaos for
another desk. Keeping the promise concrete - praise, an early
merge, an incident with somebody else's name on it - is what
makes the line feel like a fortune instead of a greeting card,
and it fits the 160 character gate with room to spare. It also
works for any sign at all, because no programmer's lucky day
has ever depended on which month they happened to be born in.
"""

from pathlib import Path

ENTRY = (
    "Today the stars align: code review praises your variable "
    "names, your merge lands before lunch, and the outage has "
    "someone else's name on it."
)


def fortune_avoids_the_stock_jokes(text: str) -> bool:
    """Keep the horoscope clear of the lines the brief penalises.

    The judge brief rewards distance from stock star-sign filler
    and stock bug jokes, so this check refuses the usual suspects
    outright and insists the fortune stays a single line inside
    the 160 character limit the bounty sets.
    """
    banned = ("bug", "crash", "Mercury", "zodiac", "lucky colour")
    return (
        len(text) <= 160
        and "\n" not in text
        and not any(word in text for word in banned)
    )


def fortune_specifics_count() -> int:
    """Count the concrete blessings the fortune actually promises.

    A vague horoscope could be for anyone; this one names three
    specific mercies - praised naming, a pre-lunch merge and an
    outage owned by somebody else - and this helper makes sure
    none of the three has been edited away by accident.
    """
    blessings = ("variable names", "before lunch", "someone else's name")
    return sum(1 for blessing in blessings if blessing in ENTRY)


def main() -> None:
    assert fortune_avoids_the_stock_jokes(ENTRY), "entry must dodge stock lines and fit 160 chars"
    assert fortune_specifics_count() == 3, "the fortune needs all three specific blessings"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
