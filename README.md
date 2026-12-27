<h1 align="center">Campus Career</h1>

<p align="center"><strong>Find internships that fit your experience and see what to do next.</strong></p>
<p align="center">A Codex skill for students who want a personal shortlist, a plan for each application and a first draft to edit.</p>

<p align="center">
  <a href="https://kongerrr5260.github.io/campus-career/"><strong>Try the live demo ↗</strong></a> &nbsp; · &nbsp;
  <a href="#install-with-codex"><strong>Install with Codex</strong></a> &nbsp; · &nbsp;
  <a href="#inside-an-application">See an application</a> &nbsp; · &nbsp;
  <a href="#alerts-and-privacy">Alerts and privacy</a>
</p>

<p align="center">
  <a href="https://kongerrr5260.github.io/campus-career/"><img src="docs/images/shortlist.png" width="780" alt="Avery’s internship board with a multicolor glass deck, pay, deadlines and progress across six sample roles"></a>
</p>
<p align="center"><sub>Explore six fictional internships in your browser. No account or installation required. Use Reset demo to start over.</sub></p>

## Inside an application

Avery helped organize a campus 5K. For a brand partnerships internship, Campus Career suggests leading with the pitch that secured a sponsor. The checklist and letter use that same example.

<table>
  <tr>
    <th width="50%">Track the next steps</th>
    <th width="50%">Review the first draft</th>
  </tr>
  <tr>
    <td valign="top"><img src="docs/images/checklist.png" width="100%" alt="Mobile checklist with a sponsorship pitch and event recap checked off, and cover letter review still open"></td>
    <td valign="top"><img src="docs/images/draft.png" width="100%" alt="Mobile cover letter draft explaining how Avery arranged a running shoe trial at race packet pickup"></td>
  </tr>
</table>

Sort by deadline, fit, company or when the listing was first seen. Star a role to come back to it, or use **Pick one** to focus on a single application. You review the materials and submit the application yourself.

## Install with Codex

Open a new private project in **Codex desktop**. Copy this prompt into the chat.

```text
Install Campus Career from https://github.com/kongerrr5260/campus-career
using SKILL.md at the repository root. Run setup in a new private workspace,
verify all four integrations and guide me through my profile and alert choices.
Build my first internship board. Ask before sending tests or enabling any
schedule. Leave all applications for my review.
```

**Requirements** · Git, Python 3.9+, Node.js with npm (24 LTS recommended) and internet access. Setup downloads dependencies and can install Python 3.11 and Chromium. Tested on macOS. Other platforms are unverified.

If Codex needs a restart, reopen the project and say **Use $campus-career to finish setup**.

### Make it yours

1. **Set your goals.** Share your program, graduation date, preferred locations and target roles. A résumé is optional.
2. **Compare opportunities.** Codex checks employer and campus listings, flags access restrictions and explains where your experience fits.
3. **Plan your week.** Ask for a schedule that balances applications with coursework, transfer deadlines and one portfolio project.

## Alerts and privacy

Start with the board alone or opt into alerts for new matches and important changes.

| Channel | What you need |
| --- | --- |
| ChatGPT | Scheduled tasks and app notifications enabled |
| Gmail | Your own connected account and confirmed address |
| iMessage | A signed-in Mac, a confirmed recipient and Messages automation permission |

Local monitoring needs an available computer. Delivery timing depends on the schedule and provider. Installing the skill alone does not activate alerts. Ask Codex to **pause all Campus Career alerts** at any time.

Keep your profile, contact details, drafts and generated board in your private workspace. Share this repository link with friends. [Review notification setup](notifications.md)

<details>
<summary><strong>What the installer downloads</strong></summary>

The [setup script](scripts/setup.py) fetches pinned revisions from four upstream projects. It runs a local browser check with sample data and keeps your personal workspace separate from the skill.

| Project | How Campus Career uses it |
| --- | --- |
| [Internio](https://github.com/ibttf/internio) | Stores listings locally through a SQLite adapter |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Checks dashboard controls in an isolated browser |
| [Job Application Agent](https://github.com/vaibhavarora14/job-application-agent) | Generates application review prompts in read-only mode |
| [Career Ops](https://github.com/career-ops-hq/career-ops) | Compares role summaries to guide résumé tailoring |

Each upstream project has its own terms. [Read the skill instructions](SKILL.md) · [View the integration code](scripts/sync.py)

</details>

### Updating an existing board

Ask Codex to update this skill from GitHub and rerun the sync command against your existing private workspace. Keep the same board title, file location and browser to retain locally saved selections. The demo and personal board share one layout. Only the demo includes sample data and the install prompt.
