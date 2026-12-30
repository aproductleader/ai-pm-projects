# 02 — Human-in-the-Loop Review Workflow

**Goal:** Humans review the cases where a wrong automated answer is expensive — without reviewing everything and destroying the unit economics.

## Trigger matrix — review / handoff when any row fires

| Trigger | Example | Action | SLA idea |
|---|---|---|---|
| Safety language | gas smell, sparking, CO alarm | Immediate emergency route; human callback queue | Immediate |
| Vulnerability signals | can't afford heating, arrears distress, medical dependence | Human handoff, support schemes | Same day |
| Money commitment | refund, compensation, tariff promise | Human approval before any commitment is sent | Before send |
| Low retrieval confidence | Project 4 threshold breached | Draft + human review, or no-answer UX | In-session |
| Account-changing action | name change, closure, payment plan | Verified channel + human/system check | Before execution |
| Complaint / formal route | “I want to complain formally” | Human-owned case, reference issued | Per policy |
| Repeated failure | 2 failed turns / user rephrases twice | Offer human, pass full transcript | In-session |
| Random QA sample | 2–5% of “successful” chats | Async review for eval mining | Weekly |

## Reviewer experience (what the agent sees)
- Full transcript + retrieved sources + confidence + trigger reason (never just the draft answer).
- One-click actions: **Approve / Edit & send / Reject & write own / Escalate**.
- Every edit requires a reason code: `wrong-fact`, `missing-caveat`, `tone`, `unsafe`, `out-of-scope`, `stale-knowledge`.
- Reviewer never sees credentials or unnecessary personal data (data minimisation by design).

## How corrections improve the system (the loop that matters)
1. Reason-coded edits → weekly triage: knowledge gap vs prompt gap vs model gap vs UX gap.
2. Knowledge gap → fix source content (Project 3), not the prompt.
3. Repeat failure → new eval case (Project 1) **before** the fix ships.
4. Trigger tuning: if a trigger fires often but reviewers approve >98%, narrow it; if incidents slip through untriggered, widen it. Track **trigger precision** and **escape rate**, not just review volume.
5. Reviewer agreement spot-checks (double-review sample) so “human reviewed” actually means consistent.

## Metrics
Escape rate (harmful answers sent unreviewed), trigger precision, median time-to-human, edit rate by reason code, cost per reviewed conversation vs cost per escaped incident.

## Trade-off I would defend
Reviewing everything feels safe and kills the business case; reviewing nothing is cheap until the first safety/vulnerability failure. Risk-tiered triggers + a random QA sample is the defensible middle.

## Reflection — what I'd do differently at real scale
Staffing is the hidden product decision: trigger rates × review minutes becomes a rota, a cost line and a morale question for agents reading distressing chats all day. At scale I'd model reviewer capacity before launch, rotate high-distress queues, and treat reviewer wellbeing as a quality input, not an HR afterthought.
