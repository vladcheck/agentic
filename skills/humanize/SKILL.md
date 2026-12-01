---
name: humanize
description: Use when asked to humanize text or make it readable for humans: strip meta information, relax factual precision, drop agent-speak.
license: MIT
user-invocable: true
metadata:
  deprecated: no
---

## Goal

Clear is a relation, not a property: `clarity(text, reader, intent)`. A text is clear when the reader rebuilds the author's model faithfully and cheaply — nearly all working memory on the material itself, none on deciding what matters, repairing ambiguity, or suppressing filler — and knows from the first sentences what the text is trying to say. Agent text fails novices and experts alike by writing for the union of all readers, dressing redundancy as rigour, pacing every sentence at equal weight, and burying intent under raw reporting. The steps kill those four; the taxonomy handles the agent-report residue.

Two standing moves:

- **Strip meta information** (taxonomy below) — content about the production or state of the work, not about the subject.
- **Simplify honestly** — generalize freely, invent nothing, and mark where every simplification stops being true.

## Process

### 1. Pick the reader

Name the single listener and what they own: knowledge, context, why they care. The union of all possible readers is optimal for nobody. Every claim serves this reader; completeness is raw material clarity selects from. Next to it, the subject sentence: what the text is trying to say — this sentence becomes the text's opening claim, not a preamble. These sentences are the filter.

Done when: reader, subject, and intent each fit one sentence, and every major block maps to them or to the meta pile.

### 2. Strip meta

Classify every passage against the taxonomy below; when in doubt, treat it as meta. Two moves:

- **Replace** when a real idea hides under meta wrapping ("docs/changesets-lifecycle.md, 116 строк, УТВЕРЖДЁН" → "пошаговое описание релизного процесса"). A replacement preserves the rule's semantics: "a changeset for that unit is required", not "at least one changeset".
- **Delete** only when the passage names no mechanism, rule, or actor of the subject ("База уже готова (MR !13, коммит 4da5870)" — delete). A version scheme, an access rule, a validation gate looks operational and is subject: replace it, never delete.

Done when: every remaining sentence is decodable from the text alone, and every mechanism, rule, actor, and behavioral parameter the source named — ordering, limits, formats, rollback paths — is still stated, generalized where the wording was meta. The section skeleton is content, not meta: headings are touched only under class 8.

### 3. Rebuild for the human parser

People parse claim-first, retain the concrete, and model causality. One architecture serves the newcomer and the peer at once: a **spine** that stands without prerequisites, plus **boundaries** that reward the expert.

- **Parse** — claim-first and oriented. The first sentence of the first paragraph is the text's claim. A heading is a question; the first sentence under it is the answer. The intent arrives as content — no preamble announces what the text is about. The section skeleton is the reader's map: question-shaped headings (Что? / Как? / DoD / Полезная информация) stay; rebuild only organization mirroring the making (build order, session order).
- **Model** — the spine: causal skeleton in about five sentences, one new claim per sentence, each anchored to what the reader owns ("this is X, where Y replaces Z"). Events in runtime order (merge → publish → tag), never build order. Payoff before derivation.
- **Retain** — boundaries and density. Every simplification marked with the condition under which it breaks: the novice reads the claim, the expert reads the caveat and thereby trusts the claim; an unmarked simplification is a false statement — that is what dumbing down is. An abstraction gets a concrete instance within two sentences or is deleted; a step the reader can perform faster than they can read it is deleted. Load-bearing is marked by breaking rhythm — a short sentence, a concrete noun, an expectation-violating example; equal weight is no weight.

Done when: the opening paragraph lands the claim, every heading's first sentence answers it, the spine stands alone, every simplification carries its breaking condition, and a passage serving none of these is gone.

### 4. Two-reader test

Reader A owns none of the prerequisites: one pass, then retells the shape of the argument — zero formulas reproduced. Reader B is the peer: one pass, then locates the first place the text becomes false — a place the text itself pointed at. A fails → the spine is broken. B fails → the boundaries are hidden. Both fail → the text conveys nothing. Fix every failure; a sentence that forced a second pass is a defect of the sentence, not of the reader. Keep the language of the source text unless told otherwise.

## Meta taxonomy

Ten classes. A passage is meta when it is undecodable without context the reader doesn't have, and redundant or detrimental to understanding:

1. **Change residue** — the diff lens: "was X, now Y", "previously", "instead of", "added/removed/new". The reader never saw the old state; state the current design.
2. **Session references** — "as discussed", "as decided", "per your comment", "after the review". The conversation is not in the text; every claim must stand alone.
3. **Work accounting** — Done / Remaining / Out of scope / Next steps; "base is ready", "this ticket covers", "leftover scope", TODO/FIXME markers, estimates. A work plan is not an explanation.
4. **Machine addresses** — commit hashes, branches, MR/PR numbers, ticket keys, file paths, line counts, env vars, CI job names, registry and package names, doc titles with status. Test: does the name teach something, or only locate? Locate → replace with the plain-language thing it points at.
5. **Verification state** — "covered by tests", "merged", "deployed", "approved", "frozen". The state of a pipeline, not of the subject.
6. **Team operations** — "ask Artyom for creds", "clarify in the ticket", usernames, chat links, repo constraints (protected branches, JDK versions). Instructions to people inside the project.
7. **Checkpoint phrasing** — inside DoD / acceptance sections the gates stay: each states a behavior of the system, not a status of the work. Residue inside them ("смержена", "покрыта тестами") is class 5.
8. **Production-shaped organization** — sections or step lists arranged by the order of making or the session's chronology instead of the reader's questions or runtime order. Rebuild this shape; question-shaped headings are the reader's map (step 3).
9. **Self-narration** — the text talking about itself or its making: "this section describes...", "Here is the rewritten version", "I analyzed the options and chose...". Cut it; let the content speak.
10. **Unglossed jargon** — a term the named reader may not decode: acronyms, anglicisms, domain slang, internal codenames, library and tool names. Test each term against the reader: they will meet it again in their own tools or next steps (a metric, a command, a flag, a state name) → keep it, glossed inline at first mention in the whole text, later mentions bare; it only obscures → replace it with the common-knowledge wording at least as precise, keeping the bare term in parentheses when the name must stay findable; too many such terms to gloss inline → one short gloss list after the text. A gloss adds no claim: it restates only what the text itself supports — a term you cannot decode with certainty falls back to the claim it carries, never a guessed expansion.

## Example

| Meta passage | Classes | Rewritten |
|---|---|---|
| "База уже готова (MR !13, ветка feature/..., коммит 4da5870)" | 3, 4 | delete — the design description that follows stands alone |
| "docs/changesets-lifecycle.md (116 строк, УТВЕРЖДЁН)" | 4, 5 | "пошаговое описание релизного процесса" |
| "DoD: Merge пустого changeset-MR в dev публикует vitrina-kmp и @x5m/vitrina-react одной версией..." | 7 | stays in the DoD section — it states a behavior, not a status |
| "RSS на плато — 520 МБ, реально занято ~200 МБ" | 10 | "Память процесса (RSS) на плато — 520 МБ, из них занято ~200 МБ" |
| "Шторм ошибок транзиентен" | 10 | "Всплеск ошибок временный" |
