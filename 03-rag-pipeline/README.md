# 03 — RAG Pipeline Spec for a Real Knowledge Base


![RAG pipeline diagram](rag-pipeline.svg)

**Knowledge base (example scope):** help-centre articles, tariff terms, billing explainers, smart-meter guides, vulnerability/support scheme pages, complaint process. **Excluded:** customer account data (that comes from account APIs with auth, never from the vector store), internal/commercially sensitive docs, out-of-date PDFs.

## Pipeline

```
Source content → clean & version → chunk → embed → index
User query → rewrite/expand → hybrid retrieve (keyword + vector)
           → rerank → confidence check → grounded generation with citations
           → post-checks (figures, dates, forbidden claims) → answer / Project-4 fallback
```

## Decisions that matter

| Decision | Choice | Why |
|---|---|---|
| Chunking | By heading/section, ~300–600 tokens, keep tables intact | Tariff/billing tables split across chunks produce wrong figures |
| Metadata per chunk | source, owner, last-reviewed date, jurisdiction, customer type (domestic/commercial), expiry | Enables filtering + stale-content alarms |
| Retrieval | Hybrid keyword + vector, top-k then rerank | Exact terms (error codes, scheme names) need keyword; paraphrases need vector |
| Grounding rule | Answer only from retrieved chunks; cite source + date | “Sounds right” is not a source in a regulated market |
| Figures/dates | Copy verbatim from chunk or account API; never compute a price in prose | Arithmetic in generation is a hallucination factory |
| Freshness | Content owner + review date per source; expired chunk = not retrievable | Stale tariff content is worse than no answer |
| Access control | Index respects source permissions; domestic/commercial separation | Prevents leaking commercial terms to domestic users and vice versa |

## Failure modes & mitigations
- **Retrieves the wrong tariff/region** → metadata filters before generation; ask clarifying question when jurisdiction/type unknown.
- **Chunk is right, answer adds a claim** → post-generation check: every figure/date must appear in a retrieved chunk or API response.
- **No relevant chunk** → Project 4 no-good-answer UX, never free-generate.
- **Conflicting sources** → prefer newest reviewed source, surface conflict to content owner, do not silently pick one for money/safety topics.
- **Prompt injection in a document** → treat retrieved text as data, not instructions; strip instruction-like content at ingestion.

## Measuring retrieval quality (separate from answer quality)
- **Recall@k** on a labelled question→source set (start: the 40 eval prompts in Project 1, labelled with correct source).
- **Citation accuracy:** % answers whose cited chunk actually supports the claim (human sample).
- **No-answer rate** and **wrong-source rate** by topic — a rising no-answer rate usually means content gaps, not model failure.
- Re-run the labelled set on every chunking/embedding/index change; treat it like a regression suite.

## Reflection — what I'd do differently at real scale
The bottleneck is never the vector database; it's content ownership. Every source needs a named owner and review date or the index quietly rots. I'd fund content operations as part of the AI business case and report stale-content rate alongside retrieval quality in the same dashboard.
