"""The First $1,000 Playbook entry.

The judge picks the plan a newcomer could most realistically follow
from a standing start, so every claim is pinned down: the specific
work (a WhatsApp agent answering messages, quoting prices, booking
appointments), who pays (clinic, salon and workshop owners), what it
costs to start (about $20 of API credits, a free WhatsApp Business
number), and how money lands inside seven days ($300 setup, half
upfront by payment link, four yeses, balances on go-live). The
program writes the plan to /output/entry.txt.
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
    "Four yeses is $1,200 contracted and $600 already landed. "
    "Days 6-7: install it, train the front desk in 20 minutes, "
    "collect the balances. Owners pay because one recovered booking "
    "a week covers the whole fee. If a niche says no, the same demo "
    "re-skins to the next one in an evening; nothing here needs an "
    "audience, ads, or capital beyond the credits."
)


def main():
    # Sandbox runs write to /output; local runs fall back to ./output.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
