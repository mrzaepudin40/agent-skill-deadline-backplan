---
name: deadline-backplan
description: Plan deadline-bound work backwards from the hard deadline — anchoring the real cutoff, placing permission and dependency gates first, building a scope-cut ladder, and protecting a final verification buffer so the work lands instead of expiring unfinished.
---

# Deadline Backplan

Most missed deadlines are not lost at the deadline. They are lost hours
earlier, when a plan built forwards from "now" quietly assumed every step
would go well, every approval would arrive instantly, and verification
would take no time. The work was nearly done — and nearly done is worth
nothing after the cutoff.

This skill plans in the other direction. Start from the moment the result
must exist, subtract verification, subtract the gates you do not control,
and only then divide what is left among the work itself. What remains is
the honest schedule — including the point at which you must cut scope
instead of hoping.

## When to use

- Any task with a hard external cutoff: a submission window, a launch, an
  expiry, a meeting, a market close, a scheduled send.
- Work that needs someone else's approval, review, or input before it can
  finish.
- Multi-step work where the last step (submit, publish, pay, deploy) is
  the only step that counts.

Do not use it for open-ended exploration with no cutoff; there, a forward
plan with checkpoints is enough.

## 1. Anchor the real deadline

Write down the deadline as a fact, not a feeling:

- **Exact cutoff** — date, time, and timezone, copied from the source
  (the rules page, the invite, the contract), never from memory.
- **What must exist at the cutoff** — the submitted artifact, the sent
  message, the merged change; not "the work, mostly".
- **Hard or soft** — does missing it destroy the value (hard), or merely
  reduce it (soft)? Plan hard deadlines as immovable.
- **Whose clock** — server time, the organizer's timezone, or yours?
  Convert once, explicitly, and state both.

If the deadline cannot be sourced, say so and treat the earliest plausible
cutoff as the anchor until it is verified.

## 2. Work backwards, not forwards

Build the timeline in reverse, subtracting before you allocate:

1. **Verification buffer** — time to confirm the result actually landed
   (read-back, receipt, final page). This is subtracted first and is
   never spent on building.
2. **Final action** — submit, publish, send, deploy; include one retry.
3. **Gates you do not control** — approvals, reviews, other people's
   inputs, rate limits, queues. Estimate their latency from evidence,
   not optimism, and add slack proportional to how unreachable the
   gatekeeper is.
4. **The work itself** — only now divide the remaining time among the
   build steps, in reverse dependency order.

If the backwards sum already exceeds the time available, the plan is
infeasible as scoped. Say so immediately and go to the scope ladder
(section 4) — do not silently compress the buffers.

## 3. Put permission and dependency gates first

The cheapest time to discover a blocked gate is at the start.

- List every step that needs permission, credentials, payment, another
  person's decision, or an external system to cooperate.
- Trigger each gate as early as it can be triggered — ask for the
  approval, request the access, and test the submission path with a
  harmless probe while there is still time to route around a refusal.
- For each gate, write the fallback: if approval never arrives, what is
  the best result that can still land before the cutoff?
- Never let a gate sit at the end of the plan untested. An untested final
  step is not a step; it is a hope.

## 4. Build a scope-cut ladder

Decide what gets cut before you are forced to decide under pressure.

- **Must** — the smallest version that still counts at the cutoff. This
  version gets built and landed first, even if it is plain.
- **Should** — improvements added only after the Must version is safely
  in, each one independently landable.
- **Could** — polish that is dropped without discussion when a checkpoint
  slips.
- Order the ladder so every rung is a complete, submittable result.
  Never build half of everything; build all of the Must, then widen.

Write the cut triggers now: "if step X is not done by checkpoint Y, drop
rung Z" — so the cut is an execution of the plan, not a fresh decision.

## 5. Set checkpoints with kill criteria

A checkpoint that only reports progress is decoration. Each checkpoint
needs a decision attached.

- Place checkpoints at the backwards-plan boundaries: gate triggered,
  Must version landable, final action started, verification complete.
- At each checkpoint, compare reality against the backwards timeline,
  not against effort spent. Effort is sunk; remaining time is the fact.
- Pre-write the kill criteria: the condition under which you stop
  improving and land what exists, and the condition under which you
  abandon and report early instead of expiring silently.
- Report a slipped checkpoint immediately, with the rung that will be
  cut to recover — while recovery is still possible.

## 6. Protect the final verification buffer

The last minutes before a cutoff are for confirming, not creating.

- Freeze changes when the verification buffer begins. Anything not yet
  landed goes to the next opportunity, not into a rushed final edit.
- Verify by reading back the landed result from the authoritative
  source: the final page, the receipt, the confirmation ID — not the
  success toast, not your own draft.
- Record the evidence (link, ID, timestamp) before reporting success.
- If verification fails inside the buffer, spend the buffer on the
  smallest fix that makes the landed result valid, then re-verify.

## Output format

```markdown
## ⏳ Deadline Backplan — <task>

- **Cutoff:** <date time timezone, sourced from …> (hard/soft)
- **Must exist at cutoff:** <the landed result>
- **Now:** <date time> · **Time remaining:** <duration>

### Backwards timeline
| By when | Milestone | Owner / gate |
|---|---|---|
| … | Verification complete, evidence recorded | self |
| … | Final action submitted (one retry included) | self |
| … | Approval / dependency gate cleared | <who> |
| … | Must version landable | self |

### Gates triggered first
- <gate> — triggered at <time>, fallback if refused: <…>

### Scope ladder
- **Must:** <smallest version that counts>
- **Should:** <independently landable improvements>
- **Could:** <polish, first to cut>
- **Cut triggers:** if <step> slips past <checkpoint>, drop <rung>

### Checkpoints & kill criteria
- <time> — <check>; if missed: <cut / land / abandon decision>

### Verification buffer
- Freeze at <time>; verify by <read-back source>; record <evidence>
```

## Rules

- Anchor the deadline from a source, with timezone; never plan against a
  remembered or assumed cutoff.
- Subtract verification, final action, and gate latency before allocating
  any build time. Buffers are not build time.
- Trigger every permission and dependency gate at the earliest possible
  moment, with a written fallback for refusal or silence.
- Land the Must version first; widen only with time that is provably
  spare. Every rung of the ladder must be independently submittable.
- Attach a decision to every checkpoint; report slips immediately with
  the rung that will be cut.
- Freeze changes inside the verification buffer and confirm the result by
  reading it back from the authoritative source before claiming success.
- If the backwards plan is infeasible, say so at the start and cut scope —
  never compress buffers silently and hope.
