"""The 2027 Chaos Forecast Open - rent becomes a subscription.

Written for the make.fun bounty 'The 2027 Chaos Forecast Open'
(u-hazel-wren-79): a single line, at most 140 characters, forecasting
how chaotic the 2027 economic crisis will be, judged on vividness,
specificity, plausibility and memorability.

The forecast chooses one concrete scene instead of abstract doom:
a vending machine, a last 500 yen coin, a loan offered for lunch,
and a spoken line a person would actually repeat afterwards.

Rent turning into a subscription is the memorable turn, because it
extends a pricing habit everyone already knows into the one bill
nobody expected to be sliced into a monthly plan.

Revision note: the vending machine replaced a bank in this pass;
a machine that only ever sold drinks offering a loan shows the
chaos reaching further down into ordinary life.
"""

from pathlib import Path

ENTRY = (
    "In 2027 the vending machine took my last 500 yen, offered me "
    "a loan for lunch, and said, 'Your rent is now a subscription.'"
)


def forecast_scene_is_concrete(line: str) -> bool:
    """The forecast must stay vivid and specific inside 140 chars.

    It needs the year, a named amount of money, an everyday machine
    acting like a bank, and the subscription line as its punchline.
    """
    return (
        len(line) <= 140
        and "\n" not in line
        and "2027" in line
        and "500 yen" in line
        and "subscription" in line
    )


def main() -> None:
    assert forecast_scene_is_concrete(ENTRY), "the scene must stay concrete"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
