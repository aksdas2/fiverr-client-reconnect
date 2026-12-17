# Fiverr Client Reconnect

A small, human-first playbook and helper for freelancers who want to reconnect with past clients on Fiverr.

It is built around one idea: a short, specific message from someone who remembers the project works better than a bulk campaign. This repo does not send anything for you.

## What is in here

| File | What it is |
|------|------------|
| `PLAYBOOK.md` | How to find people to reconnect with, what to say, and when. |
| `TEMPLATES.md` | Message templates with placeholders. Rewrite them in your own voice. |
| `draft_messages.py` | Reads a CSV of your own contacts and writes draft messages to a text file for you to review. Standard library only. |
| `sample_contacts.csv` | Fake example rows showing the expected CSV format. |

## Quick start

```bash
python3 draft_messages.py sample_contacts.csv --out drafts.txt
```

Open `drafts.txt`, edit anything that doesn't sound like you, and send each message yourself on Fiverr.

## Ground rules

- **Review every message.** The script only drafts. You decide what goes out.
- **Send one message per person.** Don't re-send to someone who hasn't replied; wait for a follow-up window instead.
- **Skip anyone you are not sure about.** People who asked you to stop, or who had a bad experience, should not get a message.
- **Keep client data private.** Your contacts file stays on your machine. The `.gitignore` already excludes it.
- **Check Fiverr's terms.** Messaging rules can change. This project does not give legal advice.

## Contributing

Pull requests that improve the playbook, add better templates, or make the draft script clearer are welcome. Please do not add code that sends messages automatically or scrapes profiles.

