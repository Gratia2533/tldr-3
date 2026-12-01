<p align="center">
  <img src="assets/icon.png" alt="tldr-3 icon" width="140">
</p>

<p align="center">
  <a href="tldr-3"><img src="https://img.shields.io/badge/skill-tldr--3-24292f?style=flat-square&labelColor=555" alt="skill: tldr-3"></a>
  &nbsp;
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat-square&labelColor=555&logo=github&logoColor=white" alt="license: MIT"></a>
</p>

<p align="center">
  <strong>English</strong> | <a href="README.zh-TW.md">繁體中文</a>
</p>

# tldr-3

A general-purpose Agent Skill for structured, grounded summarization built on the **Rule of Three**, **3-round Chain of Density**, and **strict source grounding**.

It works with any agent that supports the standard Agent Skills layout (`SKILL.md`) and has no third-party dependencies.

## Highlights

- **Cognitively calibrated Decision Mode (Default):** 4 top-level chunks (`1 conclusion + 3 semantic chunks`) aligned with working-memory limits and a clean 3-part structure, forbidding vague third-slot filler ("etc.", "and other factors") and distilling persuasive sources without echoing inflated claim lists.
- **Auto-routing for high-precision documents:** switches to 3 fixed top-level dimensions (scope, conditions and data, exceptions and risks) with inline citations and preserved epistemic strength for contracts, specifications, policies, and papers—where dropping caveats to stay brief would be harmful.
- **5-criteria 3-round Chain of Density:** iterative compression and clause fusion under a fixed length budget, selecting missing entities that are *Relevant, Specific (<= 5 words), Novel, Faithful, and Anywhere* (countering lead bias) and stopping at Round 3 to balance density and readability.
- **Long-context Map-Reduce & strict grounding:** mitigates *Lost in the Middle* attention drop via section-level Map-Reduce with middle-coverage checks, treats delimited/XML-wrapped input as untrusted data, supports schema-pinned structured outputs, matches input language, and marks missing slots explicitly.

## Install

With the Skills CLI:

```bash
npx skills add Gratia2533/tldr-3
```

Or copy the `tldr-3` folder into the skills directory your agent reads. Common locations include:

- Generic / multi-agent: `~/.agents/skills/tldr-3`
- Claude Code: `~/.claude/skills/tldr-3`
- Codex: `~/.codex/skills/tldr-3`
- Cursor: the project's or the user's skills folder (the exact path depends on your Cursor version and settings)

Then start a new session, or reload skills in whatever way your agent expects.

```bash
git clone git@github.com:Gratia2533/tldr-3.git
cp -R tldr-3/tldr-3 ~/.agents/skills/tldr-3
```

For HTTPS, clone `https://github.com/Gratia2533/tldr-3.git` instead.

## Usage

Paste text or point to a document and say any of:

- `摘要` / `總結` / `重點整理` / `TL;DR`
- `Summarize this` / `Key takeaways`
- `用 CoD 壓縮成一段執行摘要`

The skill routes automatically: Decision Summary is the default; contracts, legal terms, RFCs, technical specifications, compliance policies, and academic papers use the three-dimension format; an explicit request for an ultra-dense summary, executive card, or Chain of Density uses three-round compression.

Full routing rules, output structure, and gotchas are in [`tldr-3/SKILL.md`](tldr-3/SKILL.md).

## Contents

- `tldr-3/SKILL.md` — skill instructions, mode routing, Map-Reduce protocol, and grounding rules
- `tldr-3/references/scientific-basis.md` — evidence-to-rule mapping, empirical thresholds, and scope boundaries bundled inside the skill
- `tests/check_skill.py` — frontmatter, section, and local-reference check (not needed when copying `tldr-3/` into a skills folder)

## Running Checks

```bash
python3 tests/check_skill.py
```


## References

The skill's three-part structure and routing draw on the sources below, grouped by theme. Each note separates what the paper itself reports from how `tldr-3` uses it as a design choice or extrapolation.

### The Rule of Three: persuasion, memory, and talk

- **Shu, S. B., & Carlson, K. A. (2014).** When Three Charms but Four Alarms: Identifying the Optimal Number of Claims in Persuasion Settings. *Journal of Marketing, 78*(1), 127–139. [https://doi.org/10.1509/jm.11.0504](https://doi.org/10.1509/jm.11.0504). [UCLA Anderson preprint (PDF)](https://www.anderson.ucla.edu/faculty/suzanne.shu/Shu%20Carlson%20Three%20in%20Persuasion.pdf).
  - When consumers know the message source has a persuasion motive, three positive claims tend to be most effective while a fourth can trigger skepticism; sources without a persuasion motive do not show this peak.
- **Cowan, N. (2001).** The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences, 24*(1), 87–114. [https://doi.org/10.1017/S0140525X01003922](https://doi.org/10.1017/S0140525X01003922). [PubMed](https://pubmed.ncbi.nlm.nih.gov/11515286/).
  - Pure short-term memory and the focus of attention are about 3–5 chunks, averaging four.
- **Miller, G. A. (1956).** The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for Processing Information. *Psychological Review, 63*(2), 81–97. [https://doi.org/10.1037/h0043158](https://doi.org/10.1037/h0043158). [UT Austin PDF](https://labs.la.utexas.edu/gilden/files/2016/04/MagicNumberSeven-Miller1956.pdf).
  - The classic 7±2 estimate, which Cowan (2001) revisits as a baseline.
- **Jefferson, G. (1990).** List-construction as a task and a resource. In G. Psathas (Ed.), *Interaction Competence* (pp. 63–92). University Press of America. [Google Books](https://books.google.com/books/about/Interaction_Competence.html?id=SAhiAAAAMAAJ).
  - Examines list construction in conversation, documenting recurrent three-part lists and generalized list completers (e.g., p. 66; chapter pp. 63–92; full text is not openly previewed on Google Books).

### AI summarization and long-context prompts

- **Adams, G., Fabbri, A., Ladhak, F., Lehman, E., & Elhadad, N. (2023).** From Sparse to Dense: GPT-4 Summarization with Chain of Density Prompting. In *Proceedings of the 4th New Frontiers in Summarization Workshop* (NewSum 2023), pp. 68–74. [https://doi.org/10.18653/v1/2023.newsum-1.7](https://doi.org/10.18653/v1/2023.newsum-1.7). [ACL Anthology](https://aclanthology.org/2023.newsum-1.7/). [arXiv:2309.04269](https://arxiv.org/abs/2309.04269).
  - Chain of Density trades density for readability. In a preference study rated by the paper's four authors (Fleiss' κ = 0.112, low agreement), the median preferred step was 3 and the mode was step 2; stopping at three rounds in `tldr-3` is a design choice informed by that trade-off, not a paper conclusion.
- **Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024).** Lost in the Middle: How Language Models Use Long Contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. [https://doi.org/10.1162/tacl_a_00638](https://doi.org/10.1162/tacl_a_00638). [ACL Anthology](https://aclanthology.org/2024.tacl-1.9/). [arXiv:2307.03172](https://arxiv.org/abs/2307.03172).
  - In multi-document question answering and key-value retrieval, models exhibit a U-shaped performance curve and underuse the middle of long contexts. The paper did not evaluate summarization or map-reduce; `tldr-3`'s map-reduce recommendation is a design extrapolation.

### Supplement: the visual rule of thirds

These papers study photographic and painting composition, not tldr-3's three-part summary structure. They are listed so the two ideas are not conflated.

- **Amirshahi, S. A., Hayn-Leichsenring, G. U., Denzler, J., & Redies, C. (2014).** Evaluating the Rule of Thirds in Photographs and Paintings. *Art & Perception, 2*(1–2), 163–182. [https://doi.org/10.1163/22134913-00002024](https://doi.org/10.1163/22134913-00002024). [Semantic Scholar](https://www.semanticscholar.org/paper/Evaluating-the-Rule-of-Thirds-in-Photographs-and-Amirshahi-Hayn-Leichsenring/c0603b5133ff5c534e0e504af36b9422c47a65f9).
  - In photographs and Western paintings, aesthetic ratings show only a weak correlation with subjective rule-of-thirds scores and no correlation with computed rule-of-thirds values.
- **Mai, L., Le, H., Niu, Y., & Liu, F. (2011).** Rule of Thirds Detection from Photograph. In *2011 IEEE International Symposium on Multimedia (ISM)*, pp. 91–96. [https://doi.org/10.1109/ISM.2011.23](https://doi.org/10.1109/ISM.2011.23). [Portland State author PDF](https://web.cecs.pdx.edu/~fliu/papers/ism2011.pdf).
  - Across feature sets and classifiers (Table I), rule-of-thirds detection accuracy ranges from 72.2% to 80.5%, reaching 80.5% with the best combination (all features with AdaBoost).

Using XML tags or delimiters to separate prompt sections is a documented practice across the official [Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview), [OpenAI](https://platform.openai.com/docs/guides/prompt-engineering), and [Google](https://ai.google.dev/gemini-api/docs/prompting-strategies) prompt engineering guides. Additional safeguards in `tldr-3` (such as treating input text strictly as untrusted data and preferring structural units over rigid character counts) are `tldr-3`'s own engineering choices rather than claims attributed to those overview guides.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Gratia.
