<p align="center">
  <img src="assets/icon.png" alt="tldr-3 icon" width="140">
</p>

<p align="center">
  <a href="tldr-3"><img src="https://img.shields.io/badge/skill-tldr--3-24292f?style=flat-square&labelColor=555" alt="skill: tldr-3"></a>
  &nbsp;
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat-square&labelColor=555&logo=github&logoColor=white" alt="license: MIT"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | <strong>繁體中文</strong>
</p>

# tldr-3

通用的 Agent Skill，用**三分法則**、**三輪 Chain of Density** 與**嚴格依來源接地**，產出結構清楚、不憑空添加的摘要。

適用任何支援標準 Agent Skills 格式（`SKILL.md`）的代理，零額外相依、不綁定特定產品。

## 核心特色

- **符合認知容量的預設決策模式：** 以 4 個頂層組塊（1 句結論 + 3 個語意組塊）對齊工作記憶容量與清晰的三段結構，禁止以泛化收尾詞（「等等」、「其他相關事項」）硬湊第三點，並在摘要說服／行銷文本時過濾過度堆砌的論點清單。
- **高精確文件自動改走三維格式：** 合約、規格、合規政策與學術論文屬於非說服、重精確的情境，自動改走三個固定頂層面向（範圍、條件與數據、例外與風險），附行內出處並嚴格保留原陳述的確定性強度，避免為了精簡而漏掉關鍵但書。
- **五準則三輪 Chain of Density：** 在固定篇幅內透過壓縮與語句融合進行三輪增密，每輪嚴格依「相關、具體（<= 5 字詞）、新穎、忠實、全域取樣（對抗開頭偏誤）」五項準則補入缺漏實體，並於第 3 輪停止以平衡密度與可讀性。
- **長文本 Map-Reduce 與嚴格接地：** 針對長文件啟動分段 Map-Reduce 並檢查中段覆蓋率以對抗 *Lost in the Middle* 現象；將 XML／分隔符包裹的原文視為不可信資料防範提示詞注入，支援結構化輸出鎖定欄位數，自動匹配輸入語言，缺漏處明確標註「原文未提及」。

## 安裝

用 Skills CLI：

```bash
npx skills add Gratia2533/tldr-3
```

或把 `tldr-3` 資料夾複製到你使用的代理會讀取的 skills 目錄。常見位置例如：

- 通用／多代理：`~/.agents/skills/tldr-3`
- Claude Code：`~/.claude/skills/tldr-3`
- Codex：`~/.codex/skills/tldr-3`
- Cursor：專案或使用者的 skills 資料夾（實際路徑依 Cursor 版本與設定為準）

複製後請開新 session，或依該代理的方式重新載入 skills。

```bash
git clone git@github.com:Gratia2533/tldr-3.git
cp -R tldr-3/tldr-3 ~/.agents/skills/tldr-3
```

HTTPS 的話把 clone 網址改成 `https://github.com/Gratia2533/tldr-3.git`。

## 使用方式

貼上文字，或指向一份文件，然後說例如：

- `摘要` / `總結` / `重點整理` / `TL;DR`
- `Summarize this` / `Key takeaways`
- `用 CoD 壓縮成一段執行摘要`

Skill 會自動選擇模式：預設是決策摘要；合約、法律條款、RFC、技術規格、合規政策與學術論文改走三維格式；若明確要求超高密度摘要、執行卡或 Chain of Density，則使用三輪壓縮。

完整的路由規則、輸出結構與注意事項見 [`tldr-3/SKILL.md`](tldr-3/SKILL.md)。

## 內容

- `tldr-3/SKILL.md`：skill 說明、模式路由、Map-Reduce 流程與接地規則
- `tldr-3/references/scientific-basis.md`：內建於 skill 的文獻與規則對照表、實證門檻與適用邊界說明
- `tests/check_skill.py`：frontmatter、必要章節與本地參考連結檢查（複製安裝 `tldr-3/` 時不需要）

## 執行檢查

```bash
python3 tests/check_skill.py
```


## 參考文獻

以下依主題整理 tldr-3 結構與路由所參考的來源。每條說明會區分文獻本身的實證發現，以及 tldr-3 採納的設計選擇或延伸推論。

### 三分原則：說服、記憶與口語互動

- **Shu, S. B., & Carlson, K. A. (2014).** When Three Charms but Four Alarms: Identifying the Optimal Number of Claims in Persuasion Settings. *Journal of Marketing, 78*(1), 127–139. [https://doi.org/10.1509/jm.11.0504](https://doi.org/10.1509/jm.11.0504)。[UCLA Anderson 預印本 PDF](https://www.anderson.ucla.edu/faculty/suzanne.shu/Shu%20Carlson%20Three%20in%20Persuasion.pdf)。
  - 當消費者知道訊息來源具有說服動機時，三個正面論點通常最有效，第四個可能引發懷疑；若來源無說服動機則沒有這個峰值。
- **Cowan, N. (2001).** The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences, 24*(1), 87–114. [https://doi.org/10.1017/S0140525X01003922](https://doi.org/10.1017/S0140525X01003922)。[PubMed](https://pubmed.ncbi.nlm.nih.gov/11515286/)。
  - 純粹短期記憶與注意力焦點的容量約為 3 至 5 個組塊，平均約 4 個。
- **Miller, G. A. (1956).** The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for Processing Information. *Psychological Review, 63*(2), 81–97. [https://doi.org/10.1037/h0043158](https://doi.org/10.1037/h0043158)。[UT Austin PDF](https://labs.la.utexas.edu/gilden/files/2016/04/MagicNumberSeven-Miller1956.pdf)。
  - 早期經典的 7±2 容量估計，是 Cowan (2001) 重新檢視時的對照基準。
- **Jefferson, G. (1990).** List-construction as a task and a resource. In G. Psathas (Ed.), *Interaction Competence* (pp. 63–92). University Press of America。[Google Books](https://books.google.com/books/about/Interaction_Competence.html?id=SAhiAAAAMAAJ)。
  - 分析口語互動中的清單建構，記錄了反覆出現的三項清單結構與泛化清單收尾詞（generalized list completers，如 p. 66；全章頁碼 pp. 63–92；Google Books 未開放內文預覽）。

### AI 摘要與長文本提示設計

- **Adams, G., Fabbri, A., Ladhak, F., Lehman, E., & Elhadad, N. (2023).** From Sparse to Dense: GPT-4 Summarization with Chain of Density Prompting. In *Proceedings of the 4th New Frontiers in Summarization Workshop* (NewSum 2023), pp. 68–74. [https://doi.org/10.18653/v1/2023.newsum-1.7](https://doi.org/10.18653/v1/2023.newsum-1.7)。[ACL Anthology](https://aclanthology.org/2023.newsum-1.7/)。[arXiv:2309.04269](https://arxiv.org/abs/2309.04269)。
  - Chain of Density 在密度與可讀性之間有權衡；在由論文 4 位作者評分的偏好研究中（Fleiss' κ = 0.112，一致性偏低），偏好中位數落在第 3 步、眾數為第 2 步。tldr-3 在三輪後停止是受此權衡啟發的設計選擇，並非論文直接結論。
- **Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024).** Lost in the Middle: How Language Models Use Long Contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. [https://doi.org/10.1162/tacl_a_00638](https://doi.org/10.1162/tacl_a_00638)。[ACL Anthology](https://aclanthology.org/2024.tacl-1.9/)。[arXiv:2307.03172](https://arxiv.org/abs/2307.03172)。
  - 在多文件問答與鍵值檢索任務中，模型呈現 U 型效能曲線、容易忽略長文本中段；論文未測試摘要或 map-reduce，tldr-3 對超長文件改用 map-reduce 屬於設計上的延伸推論。

### 補充：視覺構圖的「三分法（Rule of Thirds）」

以下文獻討論的是攝影與繪畫構圖，不是 tldr-3 的三分摘要結構；列在這裡是為了避免兩者被混為一談。

- **Amirshahi, S. A., Hayn-Leichsenring, G. U., Denzler, J., & Redies, C. (2014).** Evaluating the Rule of Thirds in Photographs and Paintings. *Art & Perception, 2*(1–2), 163–182. [https://doi.org/10.1163/22134913-00002024](https://doi.org/10.1163/22134913-00002024)。[Semantic Scholar](https://www.semanticscholar.org/paper/Evaluating-the-Rule-of-Thirds-in-Photographs-and-Amirshahi-Hayn-Leichsenring/c0603b5133ff5c534e0e504af36b9422c47a65f9)。
  - 在照片與西方繪畫中，主觀美學評分與主觀三分構圖分數僅呈弱相關，與演算法計算出的三分構圖值則無相關。
- **Mai, L., Le, H., Niu, Y., & Liu, F. (2011).** Rule of Thirds Detection from Photograph. In *2011 IEEE International Symposium on Multimedia (ISM)*, pp. 91–96. [https://doi.org/10.1109/ISM.2011.23](https://doi.org/10.1109/ISM.2011.23)。[Portland State 作者 PDF](https://web.cecs.pdx.edu/~fliu/papers/ism2011.pdf)。
  - 依特徵組合與分類器不同（Table I），三分構圖偵測準確率介於 72.2%–80.5%，僅在最佳組合（全特徵搭配 AdaBoost）時達到 80.5%。

以 XML 標籤或分隔標記區隔提示段落，見於 [Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)、[OpenAI](https://platform.openai.com/docs/guides/prompt-engineering) 與 [Google](https://ai.google.dev/gemini-api/docs/prompting-strategies) 的官方 Prompt Engineering 指南。至於將輸入視為不可信資料防範注入，以及以結構單位取代僵硬字數限制等作法，屬於 tldr-3 自身的工程設計選擇，而非上述三份總覽指南的共通結論。

## 授權

以 [MIT License](LICENSE) 釋出。Copyright (c) 2026 Gratia.
