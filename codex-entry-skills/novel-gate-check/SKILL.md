---
name: novel-gate-check
description: 对中文小说章节运行脚本化发布门禁并报告所有阻断项。用户提出“门禁检查”、验证章节是否可发布、查看失败原因，或输入“/门禁检查”时使用。
---

# 门禁检查

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/gate-artifacts-spec.md`，确认 `PROJECT_ROOT` 和位于 `03_manuscript/` 的 `CHAPTER_FILE`。
2. 执行：

   ```bash
   python3 <SKILL_ROOT>/scripts/chapter_gate_check.py \
     --project-root <PROJECT_ROOT> --chapter-file <CHAPTER_FILE>
   ```

3. 读取该章 `gate_result.json`，逐项报告缺失产物、质量结论、节奏或结构错误；命令退出成功不等于 `passed: true`。
4. 只有 `passed: true` 才允许章节进入下一步或发布。失败时保持草稿状态，转入 `$novel-repair`，不得手改 `gate_result.json` 或只补关键词骗过门禁。

`/门禁检查` 是原仓库中的工作流标签。在 Codex 中使用显示名“门禁检查”或显式输入 `$novel-gate-check`。
