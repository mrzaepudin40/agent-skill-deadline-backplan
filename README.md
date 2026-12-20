# ⏳ Deadline Backplan

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-blueviolet)
![Daily Drop #007](https://img.shields.io/badge/Daily%20Drop-%23007-orange)
![Validator Passing](https://img.shields.io/badge/Validator-Passing-brightgreen)
![License MIT](https://img.shields.io/badge/License-MIT-yellow)
![GitHub stars](https://img.shields.io/github/stars/mrzaepudin40/agent-skill-deadline-backplan?style=social)
![Last commit](https://img.shields.io/github/last-commit/mrzaepudin40/agent-skill-deadline-backplan)

> **Nearly done is worth nothing after the cutoff. Plan backwards from
> the moment the result must exist — not forwards from now.**

An agent skill for deadline-bound work. Instead of dividing the time
until the deadline among the build steps and hoping, the agent anchors
the real cutoff from its source, subtracts the verification buffer, the
final action, and the latency of every gate it does not control, triggers
permission and dependency gates first, builds the smallest version that
still counts, and pre-writes the scope cuts and kill criteria — so a slip
triggers a planned cut, not a silent expiry.

Part of the **Daily Agent Skill** series: one original, copy-ready
`SKILL.md` published every day.

## ✨ Why this skill

Agents miss deadlines in a predictable way: they plan forwards, assume
approvals arrive instantly, leave the submission step untested until the
end, and spend the final minutes still building instead of verifying.
The work ends up 95% finished and 0% landed.

Deadline Backplan turns that into a discipline:

- ⚓ **Anchor the real deadline** — exact cutoff, timezone, and source;
  what must *exist* at the cutoff, not what must be "mostly done".
- 🔙 **Work backwards** — verification, final action, and gate latency
  are subtracted before any build time is allocated.
- 🚪 **Gates first** — approvals, access, and external dependencies are
  triggered and probed at the start, each with a written fallback.
- 🪜 **Scope-cut ladder** — Must / Should / Could rungs, every rung
  independently submittable, with pre-written cut triggers.
- 🚦 **Checkpoints with kill criteria** — every checkpoint carries a
  decision: cut, land what exists, or abandon and report early.
- 🧊 **Protected verification buffer** — changes freeze, the result is
  read back from the authoritative source, evidence is recorded.

## 🔄 Workflow

```mermaid
flowchart TD
    A[⚓ Anchor the real cutoff<br/>source + timezone] --> B[🔙 Subtract verification,<br/>final action, gate latency]
    B --> C{Feasible<br/>as scoped?}
    C -- No --> D[🪜 Cut to Must rung<br/>say so immediately]
    C -- Yes --> E[🚪 Trigger permission &<br/>dependency gates first]
    D --> E
    E --> F[🏗️ Build Must version<br/>landable end-to-end]
    F --> G{Checkpoint<br/>on time?}
    G -- Slipped --> H[✂️ Execute pre-written<br/>scope cut]
    H --> G
    G -- On time --> I[🚀 Final action<br/>one retry included]
    I --> J[🧊 Freeze + verify by<br/>reading back the result]
    J --> K[✅ Record evidence<br/>link / ID / timestamp]
```

## 🚀 Quick start

Copy `SKILL.md` into your agent's skills directory, or paste its contents
into the agent's instructions, then ask:

> "Use deadline-backplan for this submission. The cutoff is on the rules
> page; I need my approval before the final version goes in."

The agent returns a backwards timeline with gates triggered first, a
scope ladder with cut triggers, checkpoints with kill criteria, and a
protected verification buffer — before it starts building.

Validate this package locally:

```bash
python3 scripts/validate_skill.py
# OK: skill package is valid
```

## 📦 Output contract

Every backplan the skill produces contains:

| Section | What it guarantees |
|---|---|
| ⚓ Cutoff anchor | Exact date/time/timezone, sourced; hard vs soft |
| 🔙 Backwards timeline | Verification, final action, gates, Must version — each with a "by when" |
| 🚪 Gates first | Every approval/dependency, when triggered, fallback if refused |
| 🪜 Scope ladder | Must / Should / Could, each rung independently submittable |
| ✂️ Cut triggers | Pre-written "if X slips past Y, drop Z" decisions |
| 🚦 Kill criteria | When to land what exists; when to abandon and report early |
| 🧊 Verification buffer | Freeze time, read-back source, evidence to record |

## ✅ Quality checklist

- [ ] Deadline copied from its source, with timezone converted explicitly
- [ ] Verification buffer subtracted first and never spent on building
- [ ] Gate latency estimated from evidence, not optimism
- [ ] Every permission/dependency gate triggered at the earliest moment
- [ ] Must version is complete and submittable on its own
- [ ] Cut triggers and kill criteria written before work starts
- [ ] Changes frozen inside the verification buffer
- [ ] Success claimed only after reading back the landed result

## 📁 Repository layout

```
.
├── SKILL.md                  # the skill itself (copy this)
├── README.md                 # you are here
├── LICENSE                   # MIT
├── examples/
│   └── example.md            # a complete worked backplan
└── scripts/
    └── validate_skill.py     # package validator (no dependencies)
```

## 📚 Daily Agent Skill series

| Drop | Skill | Idea |
|---|---|---|
| #001 | [Evidence Ledger](https://github.com/mrzaepudin40/agent-skill-evidence-ledger) | Claims with sources, confidence, contradictions |
| #002 | [Handoff Packet](https://github.com/mrzaepudin40/agent-skill-handoff-packet) | Resumable state another agent can pick up cold |
| #003 | [Blast Radius Map](https://github.com/mrzaepudin40/agent-skill-blast-radius-map) | Impact before a change: proceed, shrink, stage, stop |
| #004 | [Silent Failure Sweep](https://github.com/mrzaepudin40/agent-skill-silent-failure-sweep) | Failures that look like success, hunted with canaries |
| #005 | [Ambiguity Triage](https://github.com/mrzaepudin40/agent-skill-ambiguity-triage) | Ask, assume-and-flag, or proceed — scored per unknown |
| #006 | [Idempotency Guard](https://github.com/mrzaepudin40/agent-skill-idempotency-guard) | Repeated actions made safe; recover by looking |
| #007 | **Deadline Backplan** | Plan backwards so the work lands, not expires |

## 📄 License

MIT — copy it, adapt it, ship it. See [LICENSE](LICENSE).
