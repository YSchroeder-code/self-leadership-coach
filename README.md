# Self-Leadership Coach

**A morning coach for Claude.** Each morning it has a short talk with you, checks your day against your calendar and mail, and sorts your tasks by four questions:
- urgent?
- important?
- how hard?
- would you miss it?

Then it hands over what AI can prepare and gives you a day sheet. It remembers your tasks, deadlines and the people waiting on you in its own folder, from one day to the next.

Built for the workshop *“More and more, faster and faster? Self-Leadership in the Age of AI”* at Frankfurt University of Applied Sciences, December 2026.

> 🇩🇪 Der Coach spricht Deutsch und Englisch, je nachdem, wie du ihn ansprichst. Kurzanleitung auf Deutsch weiter unten.

---

## Install in 3 steps (Claude Desktop, recommended)

1. **Download** `self-leadership-coach.zip` from the [latest release](../../releases/latest). Do not unzip it.
2. In Claude Desktop, open **Settings → Capabilities → Skills → Upload skill** and choose the ZIP.
3. Open **Cowork**, pick a folder on your computer (for example *Documents*) and write:
   **“Let's plan my day.”**

That's it. On the first run the coach sets itself up and asks you what it needs (about ten minutes, or say *“short”* and it plans right away and asks the rest over the next days):
- It explains how it remembers things: a folder *Coach* on your computer that it reads every morning, so it never asks twice and its plans fit you better each day.
- It creates that folder and checks that it can write to it.
- It checks whether your calendar and mail are connected. If not, it tells you in one sentence where to connect them.
- It asks five questions: what fills your week, your goals, fixed appointments, what gives you energy, and your working style.
- If you want, it sets up a morning run that looks through your calendar and mail every day at 7:00.

- It ends with a short trial run and your first day sheet.

Every step is ticked off in a checklist inside the folder. If you stop halfway, the coach picks up exactly where you left off. You never need to know about folders, connectors or files. The coach asks.

### Claude Code
```bash
git clone https://github.com/YSchroeder-code/self-leadership-coach.git
cp -R self-leadership-coach/self-leadership-coach ~/.claude/skills/
```
Then write in Claude Code: *“Let's plan my day.”*

---

## What a morning looks like

| Step | The coach … |
|---|---|
| 1. Empty your head | asks what is on your mind and lets you list everything |
| 2. Check | compares what you said with your calendar, mail and its memory, and asks about every clash or forgotten deadline |
| 3. Sort | sorts by urgent and important plus effort. Hard tasks come first while your head is fresh. |
| 4. Reward | asks what gives you energy today and plans it in with a fixed time. Tasks you enjoy are never handed to AI. |
| 5. Hand over | offers what AI can prepare for you: drafts, summaries, forms, research. You still send, sign and decide yourself. |
| 6. Mirror | sums up your day in four sentences: “Is that right?” |
| 7. Day sheet | gives you a calm day sheet: one task in focus with one button, the rest of the day as quiet rows |
| 8. Start | the button *Start with Claude* hands a task to a helper that prepares it as drafts while you do your part |

**Workshop demo:** write *“Workshop: Alex”* and the coach solves the workshop case and answers the four Mentimeter questions with a short reason each.

## How it works inside

The coach is an *orchestrator*. You only ever talk to the coach. In the background it starts four helpers:
- **Fetcher:** reads all your calendars and your mail and reports deadlines and clashes, each with its source. Its report lists every calendar it read.
- **Archivist:** keeps the memory folder tidy in a fixed order. It never deletes, it archives.
- **Designer:** builds the day sheet and checks it with a script before you see it.
- **Executor:** when you press *Start with Claude*, it does Claude's part of that one task: drafts in your mailbox or a file in your folder. Where Claude can open separate sessions, it runs in its own session, so you can watch and step in. It never sends, buys or deletes.

If you already keep notes about yourself (goals, weekly plan, projects), tell the coach during setup. It reads them and only asks what is missing.

```
self-leadership-coach/
├── SKILL.md                 orchestrator: modes, steps, fixed rules
├── references/              roles (coach, fetcher, archivist, designer), sorting, language,
│                            what AI can prepare, first-run setup, workshop case
├── assets/                  day sheet template, workshop card view, memory folder template
└── scripts/                 check of the day sheet before it is shown
```

## Preview: known limits

Version 1.1 is a preview. It has been tested in Claude Code with real calendars and mail, and with scenario tests. A full first run in Cowork has not been tested yet.
- **Calendar on a Mac:** In Claude Code the coach also reads the Mac Calendar app (iCloud and local calendars). In Cowork it may only see calendars connected under *Settings → Connectors*. If one is missing, tell the coach, and it will ask about your appointments.
- **Start button:** In some views the button cannot put the message into your input box. It always copies it as well and shows it on the card, so just paste it with ⌘V (Ctrl+V) and send it.
- **Helpers:** Where Claude cannot start helpers, the coach does their work itself and tells you so.

Found a problem? Open an issue.

## Privacy

- The coach only reads your calendar and mail if you connect them yourself.
- It never sends, deletes or buys anything. It only enters calendar events after you say yes.
- Its memory stays in a folder on your own computer.
- Nothing personal is in this repository. `scripts/check.py` checks that before every release.

## Kurzanleitung auf Deutsch

1. `self-leadership-coach.zip` aus dem [neuesten Release](../../releases/latest) herunterladen und nicht entpacken.
2. In Claude Desktop: **Einstellungen → Fähigkeiten → Skills → Skill hochladen** und die ZIP-Datei wählen.
3. In **Cowork** einen Ordner wählen und schreiben: **„Lass uns meinen Tag planen.“** Beim ersten Mal richtet sich der Coach selbst ein und stellt dir die nötigen Fragen.

## For developers

- `python3 scripts/check.py` checks the skill: structure, references, templates and privacy.
- `tests/` holds the scenario tests and their results.

## License

MIT, see [LICENSE](LICENSE).
