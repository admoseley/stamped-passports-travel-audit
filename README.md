# Stamped Passports & Destinations — Travel Audit

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An open-source AI skill for the community. Contributions, adaptations and practical feedback are welcome.

A reusable travel-advisor workflow for turning a partial TravelJoy proposal and a WTK traveler brief into a coherent, fully explained trip proposal.

The repository contains a portable, skills-only plugin and the underlying skill. It is designed for use in supported ChatGPT/Codex plugin environments, or as a personal skill in Codex or Claude Code. There is no hosted service, TravelJoy connection, supplier API, background automation, or booking engine.

## What the workflow delivers

Each audit produces two synchronized artifacts:

1. **TravelJoy handoff:** a revised end-to-end itinerary with the details an advisor needs to enter or update the proposal manually. It includes daily scheduling, flights, lodging, transfers, activities, meal coverage, price classifications, sources, changes and unresolved questions.
2. **Client meeting script:** concise spoken explanations, an itemized cost table, a day-by-day walkthrough, likely questions, decisions and next steps. It should help the advisor explain the value of the proposed trip without overstating inclusions or certainty.

The advisor appendix in the handoff holds the requirement matrix, findings, change log, grading, evidence and QC. Internal analysis should stay out of client-facing copy.

## Why this exists

A supplier or TravelJoy proposal can contain flights, a hotel and a few activities while still leaving important gaps: a missing airport leg, a tour without transportation, a meal incorrectly assumed included, an unrealistic arrival day, or an unknown required fee. This skill challenges those gaps before the advisor presents the trip.

A classic failure is scheduling two six-hour excursions in one day without accounting for pickup, check-in, meals and recovery. Another is adding a tour to a package total while forgetting transportation to the meeting point. The workflow makes the timing and financial consequences visible.

## Inputs to provide

Supply the actual documents rather than relying on a previous conversation's recollection:

- The TravelJoy itinerary/export containing the current proposed route and pricing.
- The WTK traveler requirements/needs document. WTK is the user's supplied brief; this package does not assume a proprietary form or invent an expansion of the acronym.
- Current supplier quotes, confirmations and cancellation/payment terms where available.
- Any newer traveler corrections, approved changes, rooming requirements, budget basis and booking status.

If a core document is missing, the assistant should ask for it and continue only a clearly labeled partial audit. Unknown information must remain unknown. No client passport numbers or payment credentials are needed in this repository.

## Workflow in detail

### Establish the baseline

Inventory each input, its date/version and the relevant pages. Extract the original flights, property, room category, occupancy, nights, transfers, tours, meals, insurance and price. Identify which items are proposed, quoted, held or booked before recommending changes.

### Audit the WTK

Map every stated requirement to supporting itinerary evidence. Distinguish must-haves, preferences and optional wishes. Record unmet or uncertain requirements. If priorities conflict, explain the compromise and ask only the questions that materially affect the outcome.

### Challenge the route and pace

Build a door-to-door timeline using local dates and time zones. Include check-in, immigration/baggage where relevant, pickup, travel, meals and recovery. Check the actual airport and property identities. Protect departure margins and lodging nights. A short activity can still consume most of a day when transport is long.

Relaxed, balanced and active pacing are proposed planning defaults. They are adjustable to the traveler and destination; they are not universal safety thresholds or supplier rules.

### Cover every meal

Account for breakfast, lunch and dinner on every destination day, and explicitly explain travel-day coverage. Identify which meals are supported by the actual rate plan, which need reservations and which cost extra. Do not assume an all-inclusive booking covers every restaurant, drink, spa service or room-service item.

A researched off-property restaurant should improve the trip, fit the route and respect the budget. Ratings need a named platform and checked date; popularity alone is not sufficient evidence of fit.

### Research current claims

Use the source hierarchy appropriate to the claim. Traveler-specific booking terms govern contracted inclusions; governments govern entry/transit rules; official operators govern operations; review sources inform subjective quality. General marketing pages do not override specific confirmations.

Live verification depends on the host's available tools. If browsing is unavailable, mark affected facts unverified. A current webpage is not a reservation, and a cached quote may have expired.

### Reconcile the price

Keep obligation, inclusion, certainty and payment timing separate. A mandatory local tax remains mandatory even when paid at the hotel. Package child prices are informational and must not be summed again. Deposits and balances are payment stages, not additional trip costs.

Show known mandatory subtotals, unresolved mandatory amounts, optional selections and discretionary allowances separately. Never replace an unknown amount with zero. Never silently sum multiple currencies or present a subtotal as a guaranteed final price.

### Produce, grade and review

Fill both templates, reconcile their dates and costs, grade the original and revised plan when supportable, and complete the QC checklist. An attractive numerical grade does not override a blocking readiness issue. Unknown mandatory costs, impossible schedules or unmet hard requirements keep the proposal provisional.

## Repository map

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── plugin.json
├── tests/
│   └── test_validator.py
└── skills/
    └── travel-audit/
        ├── SKILL.md
        ├── assets/
        │   ├── brand-style.md
        │   ├── client-meeting-script-template.md
        │   └── traveljoy-handoff-template.md
        ├── examples/
        │   └── valid-itinerary.json
        ├── references/
        │   ├── audit-workflow.md
        │   ├── fee-classification.md
        │   ├── grading-rubric.md
        │   ├── helper-format.md
        │   ├── pacing-model.md
        │   ├── quality-control.md
        │   ├── source-priority.md
        │   ├── traveljoy-fields.md
        │   └── wtk-audit.md
        └── scripts/
            └── validate-itinerary.py
```

`SKILL.md` is the entrypoint. References hold detailed decision rules. Assets are output templates and style guidance. The example is fictional. The Python script performs limited mechanical checks and has no network access or external side effects beyond reading its input and printing a report.

## Install from GitHub on another computer

Clone this public repository to your preferred local checkout. GitHub authentication is not required for a public HTTPS clone.

```sh
git clone https://github.com/admoseley/stamped-passports-travel-audit.git ~/Development/stamped-passports-travel-audit
```

Cloning downloads source. It does not by itself install or enable the skill in any application. Choose one host installation method below; avoid installing the same skill through multiple paths unless you deliberately want duplicates.

## Codex: personal skill installation

Copy the entire `skills/travel-audit` directory into `~/.agents/skills/travel-audit`, or symlink it on a system that supports symlinks. Check for an existing installation before creating it.

For a new macOS/Linux installation:

```sh
mkdir -p ~/.agents/skills
ln -s ~/Development/stamped-passports-travel-audit/skills/travel-audit ~/.agents/skills/travel-audit
```

A symlink lets the installed skill follow updates in the checkout. It requires that checkout to remain available at the same path. Start a fresh chat; restart Codex if discovery does not refresh. Invoke `$travel-audit` and provide the documents. This method installs the skill alone; no plugin marketplace is required.

## ChatGPT/Codex: plugin installation

The root `plugin.json` uses the portable Agent Plugins schema. The `skills/` directory is discovered as part of the package. No MCP declaration is present because no connector is implemented.

In a supported desktop host, register the repository/package with a personal or repository local marketplace. Preserve existing marketplace entries. For a personal marketplace rooted at your home directory, an entry can point to:

```json
{
  "name": "stamped-passports-travel-audit",
  "source": {
    "source": "local",
    "path": "./Development/stamped-passports-travel-audit"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Productivity"
}
```

This is one entry in the marketplace's `plugins` array, not the whole catalog. The catalog also needs a name. The relative source path resolves from the marketplace root, not from the `.agents/plugins` folder.

Select the local source in the Plugins Directory and install the plugin. Where the installed Codex CLI supports these commands, the existing `adrian-local` catalog can be used with:

```sh
codex plugin add stamped-passports-travel-audit@adrian-local
codex plugin list --marketplace adrian-local --json
```

Installed plugin caches are separate from the checkout. Repository edits do not automatically update a cached installation. Refresh its source and reinstall/refresh with the host's supported process when deliberately releasing changes. Do not edit caches directly.

A local installation is per computer. Signing into the same account does not establish a local marketplace on another machine. Workspace distribution is a separate administrative action. Do not assume every ChatGPT app, browser surface or workspace exposes local plugin controls.

## Claude Code installation

Claude Code can use the same instruction-only skill folder, with a different personal discovery location:

```sh
mkdir -p ~/.claude/skills
ln -s ~/Development/stamped-passports-travel-audit/skills/travel-audit ~/.claude/skills/travel-audit
```

Check for an existing destination first. Start a fresh Claude Code session and invoke `/travel-audit`. The plugin manifest here is an OpenAI portable manifest; this repository does not include a Claude plugin marketplace or `.claude-plugin/plugin.json`. Direct skill installation avoids requiring those wrappers.

A local personal Claude Code skill does not establish availability in Claude Cowork or cloud sessions. Those have their own account/workspace distribution controls.

## Invocation examples

Codex:

```text
$travel-audit
Use the attached TravelJoy proposal, WTK and supplier quote. Audit the complete trip and return both deliverables. Keep unknown mandatory costs visible.
```

Claude Code:

```text
/travel-audit
Audit these TravelJoy and WTK documents. Challenge routing and pace, cover all meals, reconcile costs and prepare the client call script.
```

Conversational convention preserved across the instructions:

```text
/travelaudit
Use the attached itinerary and WTK. Return the revised TravelJoy handoff and client meeting script, with sources and unresolved questions.
```

`/travelaudit` is a trigger convention, not a registered native slash command in this package. In Claude Code, the installed skill's native command is `/travel-audit`.

## Optional validator

Python 3 is the only runtime dependency for the helper and tests. No third-party packages or API keys are required.

```sh
python3 skills/travel-audit/scripts/validate-itinerary.py skills/travel-audit/examples/valid-itinerary.json
python3 -m unittest discover -s tests -v
```

The helper expects the compact JSON format described in [helper-format.md](skills/travel-audit/references/helper-format.md). It checks meal descriptions, timestamp offsets and ordering, schedule overlap, duplicate cost IDs, parent references and missing mandatory prices. Amounts must already be extended totals for the party.

Exit codes: `0` means no supported mechanical issues; `1` means findings; `2` means input failure. A mechanical pass does not establish real route feasibility, sufficient airport buffers, live availability, truthful sources or booking readiness.

The standard skill-creator validator may be used separately when installed with its dependencies. Earlier package creation could not run it because that environment lacked PyYAML. Do not interpret the helper tests as replacement for full host/plugin schema validation.

## Quality and release process

1. Make changes in this local checkout, not in an installed cache or iCloud archive.
2. Keep the entrypoint, references and both templates consistent.
3. Use fictional fixtures for regression checks.
4. Run helper tests and inspect relative document links.
5. Review the staged diff for private data and accidental generated files.
6. Commit and push the reviewed change to GitHub.
7. Refresh an installed copy deliberately and test a fresh chat.
8. Export a ZIP/snapshot to the shared output location when a distributable release is needed.

The package's version is in `plugin.json`. Bump it for a deliberate release when behavior/resources change; documentation-only repository setup need not change the installed workflow version. An installed copy may lag behind the repository until refreshed.

## Privacy and repository scope

This repository is public. Store only reusable instructions, synthetic examples, templates and tests here. Store real client documents and completed client audits outside the checkout. The ignored `client-data`, `inputs`, `outputs` and `private` directories help prevent accidental staging but are not a data-loss-prevention system. Always review changes before committing.

Do not add tokens, keys, passport details, payment information or private supplier/client communications. Committed material is published to GitHub and may be copied by anyone. Avoid placing sensitive content in commit messages, issues or test output.

## Permissions and operational boundaries

The workflow drafts recommendations. It does not authorize purchasing, cancelling, editing TravelJoy, sending a client message, publishing a Google Doc or changing a booking. The assistant should preserve booked commitments and explain cancellation/availability implications before recommending an alternative.

The plugin does not guarantee travel safety, immigration eligibility, restaurant access or insurance coverage. It must use available evidence and mark unresolved claims accurately rather than manufacture certainty.

## Troubleshooting

- **Skill does not appear:** verify the entire folder is in the host's discovery location, check that `SKILL.md` exists, and start a new session/restart if necessary.
- **Supporting files missing:** install the whole skill folder, not only `SKILL.md`.
- **Old behavior persists:** check whether the host uses a cached plugin instead of the checkout; refresh the actual installed source.
- **Duplicate skills appear:** review personal skill and plugin installations; remove a duplicate only after confirming which path is maintained.
- **Clone fails:** check the URL and network access. Public HTTPS cloning requires no access token; never paste credentials into a chat or README.
- **Validator rejects time:** use ISO-8601 timestamps with explicit offsets; local clock text alone is insufficient.
- **Final price cannot be given:** resolve missing mandatory costs, party basis or currency assumptions; do not force a fabricated total.
- **Another desktop uses Windows:** use its own home/discovery paths and copy the skill folder if symlink permissions are inconvenient. Mac absolute paths are not portable.

## Provenance and status

This project demonstrates how to turn domain knowledge into a reusable AI workflow with explicit inputs, structured deliverables, evidence checks, uncertainty handling and deterministic helper tests. Its initial use case is travel itinerary review; the design can be adapted to other advisory workflows.

Only generic audit guidance, templates and fictional fixtures are published. Actual WTK forms, private business procedures and client records are not part of this project. Pacing defaults, grading thresholds and schemas are configurable design choices, not supplier rules or agency policy.

Real-client end-to-end behavior, host discovery on other computers and Claude Code installation still require their respective checks. The mechanical tests do not demonstrate community adoption or certify travel feasibility.

## License and contributions

Licensed under the [MIT License](LICENSE). You may use, modify, distribute and sell copies under its terms, including retaining its copyright and permission notices. Forks do not have to publish their changes. No warranty is provided.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose improvements. Useful contributions include clearer workflows, better fictional examples, accessibility considerations, localization, host installation corrections and meaningful validator tests. Please report demonstrated behavior rather than unsupported performance claims.

The project is community-maintained as time permits; no response-time or support commitment is implied. This is an independent project, not an official TravelJoy, OpenAI or Anthropic product. The MIT license does not imply endorsement or grant rights to third-party trademarks.

## Official documentation

- [OpenAI skill creation and discovery](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI plugin packaging and marketplaces](https://developers.openai.com/plugins/build/plugins)
- [Claude Code skills](https://code.claude.com/docs/en/skills)

Product controls can change. Consult these official references for current installation behavior rather than assuming all clients have the same interface.
