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

## How a personalized message is built

The script gives you a starting draft. The best messages come from reading each client's history first. Here is the process, using a made-up client:

**Step 1: Read the conversation.** Open your Fiverr inbox with the client and read the whole thread, not just the last message. Note:
- What they asked for and what you delivered
- Any open question, unfinished item, or detail they mentioned (a launch date, a new feature, a problem)
- How the project ended

**Step 2: Check the custom offer (if there was one).** Custom offers show the scope of the work. Use it to understand what they cared about. Do not mention prices or totals in your message.

**Step 3: Read the review (optional).** Reviews are public, so it's fine to read them. Use them to understand how the client felt about the project, not to quote them. Don't write "you said I was great at X." Instead, reference the result they got.

**Step 4: Write one specific message.** Pick one real detail and ask one simple question about it.

Example, for a fictional client called "Jordan" who hired you for a landing page redesign in the summer:

> Hey Jordan! Random thought, how's the summer landing page holding up? Did the new hero section work out for the launch? If you're planning the next page, I've got a bit of room this month.

Why this works:
- It sounds like a real person, not a template.
- It names one specific project and asks an easy question.
- It states your availability once, without pressure.
- It doesn't mention price, discounts, or reviews.

**Step 5: Adjust the template.** Replace the generic draft from `draft_messages.py` with your personalized version before sending. Keep it to two or three sentences.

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
