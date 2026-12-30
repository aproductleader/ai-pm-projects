# Interview Talk Track — 5 AI PM Projects

**30-second version:** “I built five artefacts around one regulated use case — an energy AI assistant — covering evals, human-in-the-loop, RAG, failure UX and token economics, because those are the five places AI features succeed or fail in production.”

**Per project, one line each:**
1. Evals — “40 risk-tiered cases, zero tolerance on safety/privacy, ship gate by severity band not average.”
2. Human-in-the-loop — “Risk triggers + random QA sample; every correction reason-coded and turned into an eval case.”
3. RAG — “Section-level chunking, metadata filters, figures copied never computed, retrieval measured separately from answers.”
4. No-good-answer — “Fail gracefully with a route to a human and context carried over; deflection is not the goal.”
5. Token economics — “Routing and context discipline are product decisions; report cost per resolved contact next to quality.”

**Questions to invite:** Which risk tier would you set differently? Where would you spend the review budget? What would make you block launch?

**Honesty line if asked what shipped:** “These are concept artefacts on synthetic data, built from my domain experience shipping an AI virtual assistant and smart-insights products. I labelled them that way in the repo — I'd rather show my judgement than inflate a claim.”
