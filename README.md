# AI Product Management — 5 Energy Projects

Five portfolio projects for an AI assistant in a regulated energy app (domestic + commercial gas/electricity account management and smart insights).

> **Honesty note:** These are concept / synthetic-data projects built to demonstrate AI PM craft — evals, human-in-the-loop design, RAG specification, failure UX, and unit economics. They contain no employer, customer, or confidential data, and no invented shipped metrics. Where they draw on real experience (AI virtual assistant, Energy Advisor / smart insights), that is stated as context, not as a claim that these artefacts shipped.

## The five projects

| # | Project | Question it answers | Artefact |
|---|---|---|---|
| 1 | [Eval set for a hallucination-prone use case](01-eval-set/) | How do we know the assistant is safe to ship? | 40-case eval set (CSV) + scoring rubric |
| 2 | [Human-in-the-loop review workflow](02-human-in-the-loop/) | When must a human step in, and how do corrections improve the system? | Trigger matrix, queue design, feedback loop |
| 3 | [RAG pipeline spec](03-rag-pipeline/) | How does the assistant answer from real knowledge, not memory? | Chunking, retrieval, grounding & measurement spec |
| 4 | [“No good answer found” experience](04-no-good-answer/) | What happens when confidence is low? | Failure-state UX, copy, escalation paths |
| 5 | [Token cost model](05-token-cost-model/) | What does one interaction cost at scale, and what levers control it? | Runnable calculator + scenario table |

## How to talk about this in an interview (60 seconds)

“I built these five because they are the five decisions that decide whether an AI feature survives contact with a regulated customer base: can we measure quality (evals), can we catch the risky cases (human-in-the-loop), can we ground answers in approved knowledge (RAG), can we fail gracefully (no-good-answer UX), and can we afford it at 1.5M-customer scale (token economics). I used energy because that is my domain — billing, tariffs, smart-meter insights, vulnerability and safety are where a confident wrong answer does real harm.”

## Principles used across all five

1. **A confident wrong answer is worse than no answer** — especially on money, safety, and vulnerability.
2. **Measure before you ship, monitor after** — every project defines its metric and its failure threshold.
3. **Design the failure state first** — happy path is the easy part.
4. **Cost is a product decision**, not a finance afterthought.
5. **No synthetic claim is presented as a shipped result.**
