> Private local reading snapshot; captured 2026-12-20.
> Source: `/Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/coordination/manuscript_final_package_2026-12-07_C3/README_ZH.md`
> Source SHA-256: `50c8a4d26657b727c71819c7339c872698dc8ece0ee7dcd9ad83faabceba644c`
> Status: Package-local authority and verification scope for the C3 reader. Does not supersede root manuscript/architecture authority or establish submission.
> Reading aid only. Current project records govern edits and scientific facts.

---

# Ba/F3 主文 C3，2026-12-07

本包是已保留的 C2 后继版本。只小修来源窗口敏感性分析的一段，并同步字数元数据；摘要、Introduction、Methods、Discussion、Data availability、四张图、图注和参考文献未改。C2 和更早版本保留。

## 阅读与使用

- `documents/Main_manuscript.pdf`：本轮排版审阅稿，17 页。
- `documents/Main_manuscript.docx`：对应可编辑 Word 稿。
- `documents/Main_manuscript.md`：对应正文源文本。
- `qa/C2_to_C3.diff`：逐项差异。
- `review/INDEPENDENT_PARAGRAPH_REVIEW_ZH.md`：独立局部证据与措辞审阅。
- `qa/EVIDENCE_CHECK.json`：源表检查；`qa/FINAL_VERIFICATION.json`、`qa/VISUAL_REVIEW.json`：内容、结构及页面核验。

新段保留两个结果：扩大来源窗口后，Mycoplasma 相关陈述及 IL-3 依赖性测试的新增报告在 15 条记录分析中仍被捕获；17 条记录中 Ba/F3 明确归属的 genotype/target 报告增量依赖于一条被排除的 scope/version 注释记录。删去反复解释的 2→3、2→2 细数，不把报告捕获写成实验结果得到证实。源表中的 P024 和 P056 职责不同，未混为一例。

## 字数与版面

主文不含标题 3,644 词，含标题 3,732 词；摘要 202 词；图注 873 词。采用已保存 Word 段落与 Markdown 交叉核验的空白分词口径，含文内引文；主文不计摘要、Data availability、图注及参考文献。这不是 Word 原生字数面板读数。稿面显示含标题主文字数。PDF 17 页，四图、零表；Figure 3 在第 16 页完整单页。

Word 的 123 个非空段落中仅一个内容段和一个字数段改变；仅 document.xml 改变，其他包部件字节一致。图像像素与 C2 一致。17 页已查看，所有 PDF 字体嵌入。第 13 页参考文献存在继承的文本提取顺序例外，视觉上连字符正常；没有以修改参考文献掩盖提取问题。

## 边界与后续

这是局部正文修订的核验包，不能等同整项研究重新分析或所有历史候选已被科学采纳。补充材料由独立工作线维护；本包没有将其技术验收当作作者正式采纳，也不代表主文与最新 SI 的最终绑定完成。作者事实、声明和最终附件接入在最新投稿装配区另列。未上传、未投稿。

`control` 保存本次构建和核验入口，源表路径及哈希由 `PROTECTED_INPUTS.json`、证据报告保留。`qa/render_final` 是本次页面审阅证据，未列入本轮旧渲染清理名单。交付 ZIP 只含正文、精简核验和复核记录，不含全部中间页面 PNG。
