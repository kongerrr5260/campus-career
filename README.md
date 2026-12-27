# Campus Career

A Codex skill for finding internships, planning college milestones and drafting applications. Get an interactive shortlist with filters, saved roles and a checklist for each application.

## Install with Codex

Open **Codex desktop** in a new private project. Paste this prompt.

> Install the Campus Career skill from https://github.com/kongerrr5260/campus-career using the SKILL.md at the repository root. Install it for my account, then run its setup in a new private workspace outside the repository. Verify all four integrations, guide me through my profile and optional notifications, and build my first internship board. Ask before sending any test messages or enabling schedules. Leave all applications for my review.

If Codex needs a restart to discover the skill, reopen the project and say **Use $campus-career to finish setup**.

## What to expect

1. Codex checks Git, Python 3.9+, Node.js (24 LTS recommended) and npm. Allow network access and local installation when prompted. Setup can provision Python 3.11 and Chromium if needed.
2. Tell Codex your school, intended path, availability and target employers. Share a résumé if you want. Skip any question.
3. Pick board-only mode or choose supported alerts. Gmail requires your own connected account. iMessage requires a signed-in Mac and Messages permissions. ChatGPT alerts require task support and app notifications. Local checks require an available computer.
4. Review the first shortlist and drafts. Ask Codex to change your filters or pause alerts at any time.

## What gets installed

The [installer](scripts/setup.py) fetches specific revisions of four projects from their original repositories, installs dependencies and checks the board in a local browser. Tested on macOS. Other platforms are unverified.

| Project | Use |
| --- | --- |
| [Internio](https://github.com/ibttf/internio) | Listing storage using a local SQLite adapter |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Isolated browser check for the dashboard |
| [Job Application Agent](https://github.com/vaibhavarora14/job-application-agent) | Read-only application review prompts |
| [Career Ops](https://github.com/career-ops-hq/career-ops) | Comparison of role summaries for résumé tailoring |

Codex searches for jobs and manages supported schedules. The installer alone does not start a background monitor. Each upstream project has its own terms.

**Keep your workspace private.** Never commit your profile, contact details, drafts or generated board. Share this repository link instead. See [notification setup](notifications.md) for channel controls.
