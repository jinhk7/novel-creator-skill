---
name: novel-dual-review
description: 用两个相互隔离的审阅视角交叉检查中文小说章节并汇总分歧。用户提出“双审”、跨Agent审核、每十章体检，或输入“/双审”时使用。
---

# 双审

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/cross-agent-review-protocol.md`，确认 `PROJECT_ROOT`、章节号和正文。
2. 生成审核任务：

   ```bash
   python3 <SKILL_ROOT>/scripts/cross_agent_reviewer.py review \
     --project-root <PROJECT_ROOT> --chapter <N> \
     --chapter-file <CHAPTER_FILE> --writer-tool codex
   ```

3. 把同一正文、审核标准和任务分别交给两个上下文隔离的 reviewer；不要把任一 reviewer 的结果泄露给另一个。一个侧重逻辑/设定，一个侧重阅读体验/去AI化，但两者都必须独立给出 P0/P1/P2 与结论。
4. 主 Agent 对齐共同问题、保留真实分歧并给出裁决理由，然后用 `python3 <SKILL_ROOT>/scripts/cross_agent_reviewer.py record --project-root <PROJECT_ROOT> --chapter <N> --round <R> --verdict <passed|conditional|rewrite> --p0 ... --p1 ... --p2 ...` 记录汇总结论。
5. `cross_agent_reviewer.py` 只生成任务和记录结果，不会自己调用第二个 Agent。无法取得两个独立审阅结果时必须报告“双审未完成”，不得把单次自审冒充双审。

`/双审` 是原仓库中的工作流标签。在 Codex 中使用显示名“双审”或显式输入 `$novel-dual-review`。
