# The help desk example

The agent in this course is a **help desk for employees**: where is the service desk, what to do
when the printer does not work, how to get a headset, how to request leave, how to book a desk.
It reads **articles** from the bucket, looks up **contacts** and **tickets** in BigQuery, and can
create new tickets.

The data here is fake: a made-up company with `example.com` addresses.

## What the agent should answer

- **IT:** printing, broken laptop, headset/mouse/keyboard/monitor, password or locked account,
  VPN, Outlook/Teams, access to an application or folder, software, new phone/MFA, where the
  service desk is, the status of my ticket, phishing, a lost laptop or phone.
- **HR:** annual leave, sick leave, parental or special leave, payslip, bank account or address,
  hybrid work, training budget, my HR contact, first week, leaving the company.
- **Facilities:** book a desk or room, badge problems, too hot/cold or a broken light, lost and
  found, parking and bikes, canteen, visitors, cleaning, office supplies.

Not every question needs an article: "where is the canteen" is a contact, "status of my ticket"
is a ticket. 10 articles are enough for the course.

Good demo questions (one sentence, several tools):
- "I can't print and I need a new headset" → printer article and service desk contact, a ticket for the headset.
- "I lost my badge and my laptop on the train" → urgent tickets and the security team.
- "I am sick, who do I tell?" → sick leave article and the HR desk.
- "How many open tickets do I have? I am Alice." → a query on the tickets.

## The files

| File | What | Goes to |
|---|---|---|
| `articles.json` | Help articles: title, category, tags, summary, steps, contact, links | The bucket, as one Markdown file per article (`course/kb/<id>.md`), and the table `course_kb_articles` with an embedding for search by meaning |
| `contacts.json` | Teams and desks: where, when, phone, email, URL | The table `course_contacts` |
| `tickets.json` | Example tickets | The table `course_tickets` |

Rules (checked by the seeder and by `python -m unittest`):
- `category` is `IT`, `HR` or `Facilities`.
- An article `id` and a contact `topic` use only `a-z`, `0-9` and `-`; both are unique.
- Every article's `contact_topic` exists in `contacts.json`.
- Tickets: `urgency` is `low`, `medium` or `high`; `status` is `open` or `done`; dates are `YYYY-MM-DD`.

## Seed

```bash
python scripts/seed_helpdesk.py --check     # only check the JSON (no cloud)
python scripts/seed_helpdesk.py --preview   # also write the articles as Markdown to kb-preview/
python scripts/seed_helpdesk.py             # fill the bucket and BigQuery (needs .env)
```
Running it again replaces only the `course_` tables and the files under `COURSE_KB_PREFIX`.

## Search by meaning

Explained step by step in episode 7.

The full seed also stores an **embedding** of each article's title and steps (the resolution)
in `course_kb_articles.embedding`: 768 numbers from Gemini (`COURSE_EMBEDDING_MODEL`, default
`gemini-embedding-001`) that stand for the meaning. Then BigQuery `VECTOR_SEARCH` finds the
articles nearest to a question, even without the same words:

```bash
python scripts/search_helpdesk.py "my screen is black"
#   0.21  My laptop is broken  (course/kb/broken-laptop.md)
```
In a notebook: `sys.path.insert(0, "../../scripts")`, then `from search_helpdesk import search`.
With 10 articles BigQuery compares the question with every row; a vector index
(`CREATE VECTOR INDEX`) only pays off for thousands of rows. Check that the embedding model is
available in your region.

## Update the data with your own material (Copilot)

1. Open the repository in VS Code with GitHub Copilot.
2. In Copilot Chat, type `/helpdesk-data` (the prompt in `.github/prompts/helpdesk-data.prompt.md`),
   attach your PowerPoints or documents, and paste the intranet links.
3. Copilot rewrites the three JSON files in the format above.
4. Run `python scripts/seed_helpdesk.py --check` and `python -m unittest`; fix what they report.
5. Commit and push, then seed where the cloud is reachable.

Where each step runs, when the laptop cannot reach the cloud project (as with Vista):

| Step | Where |
|---|---|
| Copilot rewrites the JSON, `--check`, `python -m unittest` | Laptop (needs only `pydantic`, no login) |
| Commit and push | Laptop |
| `git pull`, then `python scripts/seed_helpdesk.py` and `scripts/search_helpdesk.py` | Workbench (JupyterLab terminal) |

**Real company content stays inside the company.** Once the JSON has real articles, contacts or
names, keep it only in the company's own repository (for example Azure Repos) and never push it
to a personal or public GitHub repository.
