# Example — a report that must be submitted by 17:00

**Situation.** At 09:00, an agent is asked to produce and submit a
quarterly report. The submission portal closes at **17:00 (organizer's
timezone, UTC+7)** — hard cutoff, taken from the portal rules page. The
final version needs the manager's approval before submission. The agent
has never used this portal before.

A forward plan would say: "8 hours — research 3h, draft 3h, polish 1h,
submit 1h." That plan spends the approval wait and the first-ever portal
attempt inside the final hour. The backplan below does the opposite.

## ⏳ Deadline Backplan — quarterly report submission

- **Cutoff:** today 17:00 UTC+7, sourced from the portal rules page (hard)
- **Must exist at cutoff:** report submitted in the portal, confirmation
  ID recorded
- **Now:** 09:00 UTC+7 · **Time remaining:** 8h

### Backwards timeline

| By when | Milestone | Owner / gate |
|---|---|---|
| 16:30 | Verification complete, confirmation ID recorded | self |
| 16:00 | Submission started (one retry included) | self |
| 15:00 | Manager approval received | manager (gate) |
| 13:00 | Must version complete and submittable | self |
| 09:15 | Portal access probed; approval request format confirmed | self |

The arithmetic: 30 min verification + 60 min submission-with-retry +
2h approval latency (the manager typically replies within 2h) leaves
4h of build time — not 8h. The plan is feasible only at Must scope
plus one Should rung.

### Gates triggered first

- **Portal access** — probed at 09:15 with a draft save. Fallback if
  access is denied: escalate to IT by 10:00; if still blocked at 13:00,
  email the report to the organizer before the cutoff and report why.
- **Manager approval** — the manager is told at 09:15: "draft ready for
  approval at 13:00, need your decision by 15:00 or I submit the Must
  version as-is." Fallback if silence: submit the Must version at 16:00
  under the pre-agreed rule, and say so in the report.

### Scope ladder

- **Must:** all required sections with verified figures, plain formatting
- **Should:** charts for the two headline metrics (independently addable)
- **Could:** appendix with raw tables, custom cover page
- **Cut triggers:** if figures are not verified by 12:00, drop charts;
  if the draft is not complete by 14:00, drop the appendix and submit
  Must only.

### Checkpoints & kill criteria

- 12:00 — figures verified? If not, cut charts immediately.
- 13:00 — Must version submittable? If not, stop all Should work.
- 15:00 — approval received? If not, prepare Must submission under the
  silence rule; do not wait past 16:00.
- Kill: if portal access is still blocked at 15:30, switch to the email
  fallback instead of gambling on a 16:55 fix.

### Verification buffer

- Freeze at 16:00; submit, then read back the portal's confirmation page
  and the submitted file itself — not the success toast.
- Record the confirmation ID and timestamp before reporting success.

## What actually happened

Figures slipped to 12:20, so the charts were cut per the trigger — no
fresh decision needed under pressure. The manager approved at 14:40.
The report was submitted at 16:05, read back from the portal, and the
confirmation ID was recorded at 16:12, inside the buffer. The appendix
was never built, and nobody missed it: the Must version landed.
