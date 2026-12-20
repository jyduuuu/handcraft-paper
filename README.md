# Personal Research Harness

本仓库维护一个供作者个人使用的轻量研究与论文 craft harness。研究构思/方法判断、论文论证/写作、图件/图组是三项并列能力；从当前问题或已有稿件进入，按需加载参考，不强迫走完整论文流程。

当前工作机制：两条研究路线都要求广域与窄域的深入文献学习；已有工作先读现行稿与自有文献包，再更新领域理解。实质任务执行“理解基线 → 诊断与预期增益 → 发展方案 → 比较/融合 → 实施复核 → 交付”的核心循环，原则按任务与决定触发。十维研究标准是参考视角，不是逐项匹配的目标。入口细节见 [craft loop](skills/research-handcraft/references/craft-loop.md) 与 [material intake](skills/research-handcraft/references/material-intake.md)。

## Skills

- [Research Handcraft](skills/research-handcraft/SKILL.md)：研究问题、方法判断、稿件论证与路由。
- [Figure Craft](skills/figure-craft/SKILL.md)：图件设计、渲染、源码链与视觉核验。
- [Writing DNA](skills/writing-dna-skill/SKILL.md)：只在需要跨文本个人写作画像时使用。

## Local installation mirrors

| Skill | Maintained here | Installed copy |
|---|---|---|
| Research Handcraft | skills/research-handcraft/ | ~/.codex/skills/research-handcraft/ |
| Writing DNA | skills/writing-dna-skill/ | ~/.codex/skills/writing-dna-skill/ |
| Figure Craft | skills/figure-craft/ | ~/Documents/deepseek-harness/default-workspace/.agents/skills/figure-craft/ |

Use the repository copies as the reviewable working version and synchronize deliberate changes to the installed copies. Do not overwrite unrelated files in the existing Figure Craft Git checkout.

## Privacy and provenance

This workspace has no configured remote. The long-running research target is [`koriyoshi2041/icml-2027-three-papers`](https://github.com/koriyoshi2041/icml-2027-three-papers); this package supplies the supporting skills. Figure Craft includes the author's own paper figures and renderer snapshots for internal reference, and Research Handcraft includes private manuscript readers and author-style material. Keep this bundle private: a reviewed private ZIP or private repository is allowed for the author's use, but do not make it public or redistribute it without a separate privacy review. The private `ai-research-playbook` and `research-ideas-collwithjy` repositories remain method references under work/source-repositories/ and are excluded from version control; their idea text has not been copied into these skills. The evidence and research notes under outputs/ and work/ remain local and are excluded from the package.

See [maintenance notes](docs/maintenance.md) for iteration and validation boundaries.
