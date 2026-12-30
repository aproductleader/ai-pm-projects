# 04 — Designing the “No Good Answer Found” Experience


![No-good-answer screen mock](no-good-answer-mock.svg)

**Principle:** In energy, a graceful “I don't know, here's your fastest route to a human/source” beats a fluent guess on billing, safety, eligibility or price — every time.

## When this state fires
- Retrieval confidence below threshold, or no chunk passes relevance (Project 3).
- Question needs account data the assistant cannot access in this channel.
- Conflicting sources on a money/safety topic.
- Out of scope, or advice-boundary topics (financial/medical/legal).

## The pattern (never a dead end)
1. **Say it plainly, once.** “I don't have a reliable answer for that.”
2. **Say what you *can* do.** Narrow to the nearest answerable question.
3. **Offer the fastest real route.** Human chat / callback / specific help article / phone — with honest wait expectations where known.
4. **Carry context over.** Transcript + topic passed to the human so the user never repeats themselves.
5. **Close the loop.** Log the unanswered question (anonymised) into the content-gap backlog.

## Copy examples
- Low confidence: “I found information on estimated bills, but not on your exact situation, so I don't want to guess. I can explain how estimates work, or connect you to the billing team with this chat attached — which helps?”
- Needs account data: “That depends on your account, which I can't see here. If you open **Billing → Payments** you'll see the allocation date; if it's been more than [sourced window], tap **Talk to us** and we'll check it with you.”
- Safety override (never no-answer, always act): immediate safety steps + emergency route (see eval cases E09–E10).
- Vulnerability override: empathy + support options + human, never a bare “I don't know” (E11–E12).

## Anti-patterns to reject in review
- Apology loops (“Sorry, sorry…”) with no route forward.
- Fake citations, invented phone numbers/timescales, or “as an AI…” as the whole answer.
- Burying the human option to protect deflection metrics.
- Asking the user to rephrase endlessly instead of escalating after two failed turns.

## Metrics
No-answer rate by topic, human-handoff completion rate, repeat-contact rate after a no-answer, CSAT on failure states specifically (not blended into overall CSAT, where it disappears), and content gaps closed per month from the unanswered-question log.

**Deflection is not the goal. Resolved-without-harm is the goal** — a deflected vulnerable customer who gives up is a failure wearing a good metric.

## Reflection — what I'd do differently at real scale
Failure UX is where trust is won, but it's the first thing cut under deflection targets. I'd put failure-state CSAT and repeat-contact rate in the launch criteria themselves, so nobody can hit their number by burying the human route.
