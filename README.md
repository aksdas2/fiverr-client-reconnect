# Fiverr Client Reconnect

A small, human-first playbook and helper for freelancers who want to reconnect with past clients on Fiverr.

It is built around one idea: a short, specific message from someone who remembers the project works better than a bulk campaign. This repo does not send anything for you.

## Why this exists

Most freelancers finish a project, move on to the next one, and forget to check back. Past clients are often the easiest source of new work, but a generic "are you hiring?" message gets ignored.

This repo gives you a simple way to:
- Find people you worked with recently.
- Write a short message that mentions their actual project.
- Keep track of who you've contacted and who replied.

It was built from a real outreach run, then cleaned up so it contains no client data.

## What is in here

| File | What it is |
|------|------------|
| `PLAYBOOK.md` | How to choose who to contact, what to say, when to send, and how to follow up. |
| `TEMPLATES.md` | Message templates with placeholders. Rewrite them in your own voice. |
| `draft_messages.py` | Reads a CSV of your own contacts and writes draft messages to a text file for you to review. Standard library only. |
| `sample_contacts.csv` | Fake example rows showing the expected CSV format. |
| `.gitignore` | Keeps your real contacts and drafts out of version control. |

## How to use it

1. **Clone the repo**
   ```bash
   git clone https://github.com/aksdas2/fiverr-client-reconnect.git
   cd fiverr-client-reconnect
   ```

2. **Make your own contacts file.** Copy the sample and fill it in with your real clients. Keep it private.
   ```bash
   cp sample_contacts.csv contacts.csv
   ```
   Columns:
   - `username`: the Fiverr username (used only as a label)
   - `first_name`: how you address the person
   - `project`: a one-line description of the past project, for example "the checkout redesign"
   - `last_contact`: date of your last conversation, `YYYY-MM-DD` (optional)
   - `status`: one of `new`, `messaged`, `replied`, `hired`, `not now`, `do not contact`

3. **Generate drafts.**
   ```bash
   python3 draft_messages.py contacts.csv --out drafts.txt
   ```
   Rows marked `do not contact`, `hired`, or `not now` are skipped. Rows marked `messaged` are skipped unless you add `--include-messaged`.

4. **Review and send.** Open `drafts.txt`, edit anything that doesn't sound like you, and send each message yourself on Fiverr. Then update the status in your contacts file.

No Python packages are needed. Python 3.8 or newer is enough.

## Ground rules

- **Review every message.** The script only drafts. You decide what goes out.
- **Send one message per person.** Don't re-send to someone who hasn't replied. Wait 3 to 4 weeks for a single follow-up.
- **Skip anyone you're not sure about.** People who asked you to stop, or who had a dispute, should not get a message.
- **Don't mention prices, discounts, or review requests** in these messages. They tend to make the message feel like a sales pitch.
- **Keep client data private.** Your contacts file stays on your machine.
- **Check Fiverr's terms.** Messaging rules can change, and this project does not give legal advice.

## Why there's no auto-send

Automatic sending to many past clients looks like spam to them, and it's likely to break Fiverr's messaging rules. This project is intentionally draft-only.

## Contributing

Pull requests that improve the playbook, add better templates, or make the draft script clearer are welcome. Please do not add code that sends messages automatically or scrapes profiles or reviews.

## License

MIT. See [LICENSE](LICENSE).
