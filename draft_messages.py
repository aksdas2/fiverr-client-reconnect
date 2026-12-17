#!/usr/bin/env python3
"""Draft reconnect messages from a local CSV of your own contacts.

This script never connects to Fiverr and never sends anything. It reads a CSV,
picks a template for each contact, fills in the placeholders, and writes the
drafts to a text file so you can review and send them yourself.

CSV columns (header row required):
    username      Fiverr username (used only as a label in the output)
    first_name    How you address the person
    project       One-line description of the past project, e.g. "the checkout redesign"
    last_contact  Date of your last conversation, YYYY-MM-DD (optional)
    status        One of: new, messaged, replied, hired, not now, do not contact

Rows with status "do not contact", "hired" or "not now" are skipped.
Rows marked "messaged" are skipped unless --include-messaged is given.
"""

import argparse
import csv
import sys
from datetime import date, datetime

SKIP_STATUSES = {"do not contact", "hired", "not now"}

TEMPLATES = {
    "recent": (
        "Hi {first_name}, I hope {project} is going well. I'd love to hear how it "
        "turned out. I'm available for new work right now, so if anything is on your "
        "list, let me know."
    ),
    "older": (
        "Hey {first_name}, I was thinking about {project} recently. How has it held "
        "up? If you're planning something new, I'd be glad to help."
    ),
}

RECENT_DAYS = 180


def pick_template(last_contact: str) -> str:
    """Use the 'recent' template if the last contact was within RECENT_DAYS."""
    if not last_contact:
        return TEMPLATES["older"]
    try:
        last = datetime.strptime(last_contact.strip(), "%Y-%m-%d").date()
    except ValueError:
        return TEMPLATES["older"]
    return TEMPLATES["recent"] if (date.today() - last).days <= RECENT_DAYS else TEMPLATES["older"]


def build_drafts(rows, include_messaged: bool):
    drafts = []
    for row in rows:
        status = (row.get("status") or "new").strip().lower()
        if status in SKIP_STATUSES:
            continue
        if status == "messaged" and not include_messaged:
            continue
        template = pick_template(row.get("last_contact", ""))
        text = template.format(
            first_name=(row.get("first_name") or "there").strip(),
            project=(row.get("project") or "your project").strip(),
        )
        drafts.append((row.get("username", "").strip(), text))
    return drafts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_path", help="Path to your contacts CSV")
    parser.add_argument("--out", default="drafts.txt", help="Where to write drafts (default: drafts.txt)")
    parser.add_argument("--include-messaged", action="store_true",
                        help="Also draft messages for contacts already marked 'messaged'")
    args = parser.parse_args()

    with open(args.csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    drafts = build_drafts(rows, args.include_messaged)

    with open(args.out, "w", encoding="utf-8") as out:
        for username, text in drafts:
            out.write(f"To: {username}\n{text}\n\n")

    print(f"Wrote {len(drafts)} draft(s) to {args.out}. Review them before sending anything.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
