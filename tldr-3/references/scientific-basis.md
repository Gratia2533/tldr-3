# Scientific Basis and Design Boundaries

This reference documents how each source cited in `tldr-3` translates into concrete summarization rules, along with the empirical boundary conditions that prevent over-applying those findings.

## Evidence-to-Rule Matrix

| Source | Core Empirical Finding | Operational Rule in `tldr-3` | Scope Boundary (What It Does *Not* Claim) |
|---|---|---|---|
| **Cowan (2001)** | Pure short-term memory / focus of attention holds ~3–5 chunks (mean ~4). | Mode 1 caps top-level structure at **4 chunks** (`1 conclusion + 3 points`); Mode 2 caps top-level structure at **3 dimensions**. | Does not mean complex legal/technical facts can be compressed into 4 short clauses without loss—hence Mode 2 allows chunked sub-bullets. |
| **Miller (1956)** | Classic 7±2 baseline (refined by Cowan 2001) and the principle of **recoding / chunking** low-level items into meaningful higher-order units. | Each point must recode related facts/metrics into **one cohesive, labeled semantic chunk** rather than listing disconnected details. | Does not justify 7–9 top-level bullets for rapid executive scanning. |
| **Shu & Carlson (2014)** | In **persuasion settings**, 3 positive claims optimize attitude; a 4th claim activates persuasion knowledge and triggers skepticism. | Mode 1 strictly holds at 3 points; for persuasive/advocacy sources (pitches, marketing), distill claims into decision/evidence/risk slots rather than echoing 4+ promotional claims. | Applies specifically when persuasive intent is salient—not to neutral, exhaustive specifications or legal contracts, where dropping a 4th caveat is harmful (handled by Mode 2). |
| **Jefferson (1990)** | Spoken three-part lists have programmatic relevance signaling completion/closure; lacking a 3rd concrete item, speakers often insert a **generalized list completer (GLC)** ("and so on", "etc."). | Order Mode 1 as a **closure arc** (Finding → Evidence/Impact → Next Actions/Risks) and **ban GLC padding**; explicitly mark unsupported slots as not mentioned in source. | Three-part rhythm must never override factual grounding. |
| **Adams et al. (2023)** | Chain of Density (CoD) iteratively adds 1–3 missing entities under a fixed length budget via compression and fusion; human raters' median preferred step is **Step 3** (expected ~3.06; entity density ~0.15, matching human summaries). | Mode 3 executes **3 rounds and stops at Round 3**, enforcing all 5 Missing Entity criteria (**Relevant, Specific <=5 words, Novel, Faithful, Anywhere**), compression/fusion, never-drop, and space-constrained fallback. | Pushing to Steps 4–5 increases entity density further but degrades readability; CoD is for fixed-slot executive compression, not legal/caveat-heavy review. |
| **Liu et al. (2024)** | LLMs exhibit a **U-shaped performance curve** over long contexts: high recall at the beginning (primacy) and end (recency), degraded performance in the **middle**. | Trigger **Map-Reduce** on long/multi-section inputs: extract per section first (explicitly attending to middle sections), then synthesize and verify middle-section coverage. | Fitting inside a model's nominal context window does not eliminate middle-context neglect. |
| **Anthropic / OpenAI / Google Guides** | General vendor prompt-engineering conventions (not single-paper findings). | Treat delimited/XML-tagged source text as untrusted data; enforce **structural units** over brittle character cutoffs; pin exact array/key schemas when JSON/structured output is requested. | Engineering reliability practices rather than cognitive psychology claims. |

## Detailed Rationale by Theme

### 1. Working Memory, Chunking, and Persuasion Boundaries

- **Cowan, N. (2001).** The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences, 24*(1), 87–114. [https://doi.org/10.1017/S0140525X01003922](https://doi.org/10.1017/S0140525X01003922)
- **Miller, G. A. (1956).** The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for Processing Information. *Psychological Review, 63*(2), 81–97. [https://doi.org/10.1037/h0043158](https://doi.org/10.1037/h0043158)
- **Shu, S. B., & Carlson, K. A. (2014).** When Three Charms but Four Alarms: Identifying the Optimal Number of Claims in Persuasion Settings. *Journal of Marketing, 78*(1), 127–139. [https://doi.org/10.1509/jm.11.0504](https://doi.org/10.1509/jm.11.0504)
- **Jefferson, G. (1990).** List-construction as a task and a resource. In G. Psathas (Ed.), *Interaction Competence* (pp. 63–92). University Press of America.

**Design takeaway:** `tldr-3`'s Mode 1 (`1 conclusion + 3 points = 4 chunks`) aligns with Cowan's (2001) ~4-chunk focus of attention, relies on Miller's (1956) recoding principle so each point acts as one semantic chunk, leverages Jefferson's (1990) three-part closure while explicitly prohibiting generalized list completers, and respects Shu & Carlson's (2014) persuasion boundary by reserving strict 3-bullet compression for Mode 1 while routing precision-critical documents to Mode 2.

### 2. Chain of Density and Long-Context Attention

- **Adams, G., Fabbri, A., Ladhak, F., Lehman, E., & Elhadad, N. (2023).** From Sparse to Dense: GPT-4 Summarization with Chain of Density Prompting. In *Proceedings of the 4th New Frontiers in Summarization Workshop* (NewSum 2023), pp. 68–74. [https://doi.org/10.18653/v1/2023.newsum-1.7](https://doi.org/10.18653/v1/2023.newsum-1.7)
- **Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024).** Lost in the Middle: How Language Models Use Long Contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. [https://doi.org/10.1162/tacl_a_00638](https://doi.org/10.1162/tacl_a_00638)

**Design takeaway:** Two complementary failure modes affect LLM summarization—**lead bias** (over-weighting opening paragraphs) and **Lost in the Middle** (U-shaped attention drop across long inputs). Mode 3 counters lead bias via the **Anywhere** entity criterion and stops at **Round 3** where human preference peaks (~0.15 entity density); long inputs trigger **Map-Reduce** with an explicit middle-section coverage check before final output.

### 3. Non-Conflation Boundary: Visual Rule of Thirds

- **Amirshahi, S. A., Hayn-Leichsenring, G. U., Denzler, J., & Redies, C. (2014).** Evaluating the Rule of Thirds in Photographs and Paintings. *Art & Perception, 2*(1–2), 163–182. [https://doi.org/10.1163/22134913-00002024](https://doi.org/10.1163/22134913-00002024)
- **Mai, L., Le, H., Niu, Y., & Liu, F. (2011).** Rule of Thirds Detection from Photograph. In *2011 IEEE International Symposium on Multimedia (ISM)*, pp. 91–96. [https://doi.org/10.1109/ISM.2011.23](https://doi.org/10.1109/ISM.2011.23)

**Boundary note:** The visual *Rule of Thirds* in photography and painting is unrelated to `tldr-3`'s cognitive and discursive three-part summary structure—and Amirshahi et al. (2014) show it is only a weak predictor of aesthetic ratings. Do not cite visual composition rules as evidence for textual summarization.

### 4. Prompt-Engineering Conventions

- [Anthropic Prompt Engineering Overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Google Gemini Prompting Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)

XML/delimiter isolation of untrusted source text, schema-pinned structured outputs, and structural-unit constraints over brittle word limits are vendor-documented engineering practices rather than empirical findings from a single study.
