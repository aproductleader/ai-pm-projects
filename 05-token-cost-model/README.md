# 05 — Token Cost Model for an AI Feature

> Prices below are **illustrative placeholders** (USD per 1M tokens), not a vendor quote. Replace with current contracted pricing before any business case. The value is the model structure and the levers, not the third decimal place.

## Formula
`cost per chat = turns × [(input_tokens/1M × input_price) + (output_tokens/1M × output_price)]`

Input tokens are usually the silent killer: system prompt + retrieved RAG chunks + chat history are re-sent on **every** turn.

## Scenarios (see [`scenarios.csv`](scenarios.csv), runnable [`calculator.py`](calculator.py))

| Scenario | Input tok/chat | Output tok/chat | Cost/chat | Cost/month | Cost/year |
|---|---:|---:|---:|---:|---:|
| Small model, lean prompt | 1,800 | 250 | $0.0004 | $42.00 | $504.00 |
| Small model, rich RAG context | 3,500 | 350 | $0.0007 | $73.50 | $882.00 |
| Mid model, rich RAG context | 3,500 | 350 | $0.0123 | $1,225.00 | $14,700.00 |
| Large model, rich RAG context | 3,500 | 350 | $0.0227 | $2,275.00 | $27,300.00 |
| Mid model, rich RAG, 1M chats/mo | 3,500 | 350 | $0.0123 | $12,250.00 | $147,000.00 |
| Routed: 80% small / 20% mid (blended) | 3,500 | 350 | $0.0030 | $303.80 | $3,645.60 |

Reading: moving from a lean small-model design to a large model with rich RAG context multiplies cost per chat by roughly **54x** in these illustrative prices — before volume growth. At 1M chats/month, mid vs large model is roughly $147k vs $273k a year on these placeholders, and multi-turn chats multiply that further — which is why model choice belongs in product review, not just engineering.

## Levers, in order of impact
1. **Model routing** — small model for classification/simple FAQs, mid/large only for complex or high-risk turns (blended row above).
2. **Context discipline** — fewer, better RAG chunks (Project 3 reranking); summarise history instead of resending it; cache static system prompt where the vendor supports prompt caching.
3. **Output caps** — short answers are cheaper *and* usually clearer; cap tokens per intent.
4. **Deflect before the model** — deterministic answers (balance, payment date) from APIs/UI, no LLM call at all.
5. **Cache repeat answers** for stable FAQs, invalidated when source content changes.
6. **Human review cost (Project 2)** — add reviewer minutes × loaded cost for triggered chats; compare against escape-incident cost, not against zero.

## Unit-economics framing for leadership
Report **cost per resolved contact** (total model + review + platform cost ÷ contacts resolved without repeat contact), alongside quality gates from Project 1. A cheaper model that fails Critical evals or doubles repeat contacts is not cheaper.

## Reflection — what I'd do differently at real scale
Token cost is the visible line; the real economics include review labour, repeat contacts from wrong answers, and complaint handling. I'd report cost per resolved contact with quality gates attached, and re-run this model at every pricing or model change — unit economics expire faster than roadmaps.
