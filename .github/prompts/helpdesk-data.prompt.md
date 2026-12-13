---
description: Turn attached documents and links into the help desk JSON (articles, contacts, tickets)
---

Update the help desk data in `data/helpdesk/` from the material I attached (PowerPoints,
documents, intranet links).

Follow the format and rules in `data/helpdesk/README.md` and the pydantic classes `Article`,
`Contact` and `Ticket` in `scripts/seed_helpdesk.py`. Keep the same JSON shape as the current files.

- `articles.json`: one article per question an employee asks (for example "the printer does not
  work"). Short, practical steps in plain English, one action per step. `category` is `IT`, `HR`
  or `Facilities`. `id` is short, lowercase, with dashes. Put the intranet links from the material
  in `links`. Every article has a `contact_topic` that exists in `contacts.json`.
- `contacts.json`: the teams and desks named in the material, with location, opening hours,
  phone, email and URL. Write `unknown` when the material does not say; never invent a phone
  number, email address or URL.
- `tickets.json`: keep the example tickets unless I ask for others. Use only made-up employee
  names, never real people.
- Use only facts from the attached material. If something is unclear, list it at the end of your
  answer instead of guessing.

When you are done, run `python scripts/seed_helpdesk.py --check` and `python -m unittest`, and fix
anything they report.
