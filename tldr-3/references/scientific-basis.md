# Scientific Basis and Design Boundaries

This reference documents how each source cited in `tldr-3` relates to concrete summarization rules, explicitly separating what each paper empirically reports from `tldr-3`'s design choices and extrapolations.

## Evidence-to-Rule Matrix

| Source | What the Paper Reports | How `tldr-3` Uses It (Design Choice / Extrapolation) | Scope Boundary (What It Does *Not* Claim) |
|---|---|---|---|
| **Cowan (2001)** | Pure short-term memory / focus of attention holds ~3–5 chunks (mean ~4). | Mode 1 caps top-level structure at **4 chunks** (`1 conclusion + 3 points`); Mode 2 caps top-level structure at **3 dimensions**. | Does not mean complex legal/technical facts can be compressed into 4 short clauses without loss—hence Mode 2 allows chunked sub-bullets. |
| **Miller (1956)** | Classic 7±2 baseline (revisited by Cowan 2001) and **recoding / chunking** low-level items into meaningful higher-order units. | Each point recodes related facts/metrics into **one cohesive, labeled semantic chunk** rather than listing disconnected details. | Does not justify 7–9 top-level bullets for rapid executive scanning. |
| **Shu & Carlson (2014)** | When consumers **know the message source has a persuasion motive**, 3 positive claims optimize attitude while a 4th can trigger skepticism; sources without a persuasion motive do not show this peak. | Mode 1 strictly holds at 3 points; for persuasive/advocacy sources (pitches, marketing), distill claims into decision/evidence/risk slots rather than echoing 4+ promotional claims. | Applies specifically when a persuasion motive is known—not to neutral, exhaustive specifications or legal contracts, where dropping a 4th caveat is harmful (handled by Mode 2). |
| **Jefferson (1990)** | Documents recurrent three-part list construction and **generalized list completers (GLCs)** (e.g., "and everything like that") in conversation (e.g., p. 66; chapter pp. 63–92; full text not openly previewed on Google Books). | Orders Mode 1 as a coherent 3-slot arc (Finding → Evidence/Impact → Next Actions/Risks) and **bans GLC padding**; unsupported slots are marked explicitly as not mentioned in source. | Three-part rhythm must never override factual grounding. |
| **Adams et al. (2023)** | Chain of Density (CoD) iteratively adds 1–3 missing entities under a fixed length budget via compression and fusion. In a preference study rated by the **paper's 4 authors** (Fleiss' κ = 0.112, low agreement), median preferred step was **3** (entity density ~0.15) and mode was **step 2**. | Mode 3 executes **3 rounds and stops at Round 3** as a **design choice** informed by the density–readability trade-off, enforcing all 5 Missing Entity criteria (**Relevant, Specific <=5 words, Novel, Faithful, Anywhere**), compression/fusion, never-drop, and space-constrained fallback. | Stopping at Round 3 is a `tldr-3` design choice, not a paper mandate; author preference agreement was low (κ = 0.112) and CoD is not suited for caveat-heavy legal review. |
| **Liu et al. (2024)** | In **multi-document question answering and key-value retrieval**, LLMs show a **U-shaped performance curve** and underuse the **middle** of long contexts. | **Design extrapolation:** trigger **Map-Reduce** on long/multi-section inputs (extract per section with explicit middle-section coverage, then synthesize and check middle retention). | The paper did **not** evaluate summarization or map-reduce; applying Map-Reduce to long summaries is a defensive design extrapolation. |
| **Anthropic / OpenAI / Google Guides** | All three official overview guides document using **XML tags or delimiters to separate prompt sections**. | `tldr-3` respects delimited/XML-wrapped source boundaries; additionally, treating input strictly as untrusted data, pinning structured-output schemas, and prioritizing structural units over brittle word counts are **`tldr-3`'s own engineering choices**. | Do not attribute untrusted-input isolation, schema-pinned arrays, or structural-unit budgets as consensus claims of those three overview pages. |

## Detailed Rationale by Theme

### 1. Working Memory, Chunking, and Persuasion Boundaries

- **Cowan, N. (2001).** The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences, 24*(1), 87–114. [https://doi.org/10.1017/S0140525X01003922](https://doi.org/10.1017/S0140525X01003922)
- **Miller, G. A. (1956).** The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for Processing Information. *Psychological Review, 63*(2), 81–97. [https://doi.org/10.1037/h0043158](https://doi.org/10.1037/h0043158)
- **Shu, S. B., & Carlson, K. A. (2014).** When Three Charms but Four Alarms: Identifying the Optimal Number of Claims in Persuasion Settings. *Journal of Marketing, 78*(1), 127–139. [https://doi.org/10.1509/jm.11.0504](https://doi.org/10.1509/jm.11.0504)
- **Jefferson, G. (1990).** List-construction as a task and a resource. In G. Psathas (Ed.), *Interaction Competence* (pp. 63–92). University Press of America. [Google Books](https://books.google.com/books/about/Interaction_Competence.html?id=SAhiAAAAMAAJ)

**Design takeaway:** `tldr-3`'s Mode 1 (`1 conclusion + 3 points = 4 chunks`) aligns with Cowan's (2001) ~4-chunk focus of attention, applies Miller's (1956) recoding principle so each point forms one semantic chunk, avoids the generalized list completers documented by Jefferson (1990, e.g., p. 66), and respects Shu & Carlson's (2014) persuasion-motive boundary by keeping strict 3-bullet compression in Mode 1 while routing non-persuasive, precision-critical documents to Mode 2.

### 2. Chain of Density and Long-Context Attention

- **Adams, G., Fabbri, A., Ladhak, F., Lehman, E., & Elhadad, N. (2023).** From Sparse to Dense: GPT-4 Summarization with Chain of Density Prompting. In *Proceedings of the 4th New Frontiers in Summarization Workshop* (NewSum 2023), pp. 68–74. [https://doi.org/10.18653/v1/2023.newsum-1.7](https://doi.org/10.18653/v1/2023.newsum-1.7)
- **Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024).** Lost in the Middle: How Language Models Use Long Contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. [https://doi.org/10.1162/tacl_a_00638](https://doi.org/10.1162/tacl_a_00638)

**Design takeaway:** Mode 3 adopts CoD's 5 Missing Entity criteria (including **Anywhere** to counter lead bias) and stops at **Round 3** as a design choice informed by Adams et al. (2023)—noting that the preference study was rated by the four authors with low agreement (Fleiss' κ = 0.112; median = step 3, mode = step 2). For long inputs, `tldr-3` extrapolates from Liu et al.'s (2024) U-shaped performance curve in QA and key-value retrieval by introducing a **Map-Reduce** pre-processing pass and middle-section coverage check.

### 3. Non-Conflation Boundary: Visual Rule of Thirds

- **Amirshahi, S. A., Hayn-Leichsenring, G. U., Denzler, J., & Redies, C. (2014).** Evaluating the Rule of Thirds in Photographs and Paintings. *Art & Perception, 2*(1–2), 163–182. [https://doi.org/10.1163/22134913-00002024](https://doi.org/10.1163/22134913-00002024)
- **Mai, L., Le, H., Niu, Y., & Liu, F. (2011).** Rule of Thirds Detection from Photograph. In *2011 IEEE International Symposium on Multimedia (ISM)*, pp. 91–96. [https://doi.org/10.1109/ISM.2011.23](https://doi.org/10.1109/ISM.2011.23)

**Boundary note:** The visual *Rule of Thirds* in photography and painting is unrelated to `tldr-3`'s textual summary structure. Amirshahi et al. (2014) found aesthetic ratings show only a weak correlation with subjective rule-of-thirds scores and no correlation with computed rule-of-thirds values; Mai et al. (2011, Table I) reported detection accuracy ranging from 72.2% to 80.5% depending on features and classifier (80.5% with all features + AdaBoost). Do not cite visual composition rules as evidence for textual summarization.

### 4. Prompt-Engineering Guides and `tldr-3` Engineering Choices

- [Anthropic Prompt Engineering Overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Google Gemini Prompting Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)

All three overview guides recommend using XML tags or clear delimiters to separate prompt sections. Additional reliability rules in `tldr-3`—treating source text strictly as untrusted data, pinning 3-slot schemas when structured JSON output is requested, and enforcing structural units over rigid character counts—are `tldr-3`'s own engineering choices rather than consensus claims attributed to those three overview pages.
