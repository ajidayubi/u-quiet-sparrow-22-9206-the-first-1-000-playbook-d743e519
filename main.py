"""A practical playbook for earning a first thousand dollars.

The plan targets small local businesses whose phones ring while nobody
is free to pick up: dental clinics, salons, and car workshops. In the
first two days you build a single WhatsApp agent that answers customer
messages, quotes prices from a sheet, and books appointments into a
calendar. The next stretch is pure outreach, showing owners a short
demo running on their own price list and charging a setup fee with
half paid upfront. The final days go to installation and a quick
front-desk training session, so four yeses land past the goal.
"""

import os

ENTRY = (
    "Days 1-2: pick one niche with ringing phones and nobody free to "
    "answer them — dental clinics, salons, car workshops. Build one "
    "demo agent that answers WhatsApp messages, quotes prices from a "
    "sheet, and books appointments into a calendar; cost is about $20 "
    "of API credits and a free WhatsApp Business number. Days 3-5: "
    "message or walk into 60 owners with a 60-second demo running on "
    "their own price list; offer setup for $300, half upfront by "
    "payment link, balance on go-live, first month of tweaks free. "
    "Four yeses is $1,200 contracted and $600 already landed. Days "
    "6-7: install it, train the front desk in 20 minutes, collect "
    "the balances. Owners pay because one recovered booking a week "
    "covers the whole fee. If a niche says no, the same demo re-skins "
    "to the next one in an evening; nothing here needs an audience, "
    "ads, or capital beyond the credits."
)


def main():
    # Fall back to a local output folder when /output is not mounted.
    if os.path.isdir("/output"):
        output_dir = "/output"
    else:
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
