---
name: novel-repair
description: 修复中文长篇小说当前章节的质量门禁失败。用户提出“修复本章”、门禁未通过、章节需要按校验报告返工，或必须恢复被门禁阻断的写作流程时使用；这是 Novel Claude AI 在 Codex 中对应“修复本章”的原生入口。
---

# 修复本章

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，遵守门禁失败后禁止继续写下一章的规则。
2. 确认小说 `PROJECT_ROOT` 和失败章节。优先读取最新的 `gate_result.json`、对应 `quality_report.json` 与 `04_editing/gate_artifacts/`，不得凭印象猜测失败原因。
3. 把相邻的 `../novel-claude-ai` 解析为绝对 `SKILL_ROOT`。先生成最短修复计划：

   ```bash
   python3 <SKILL_ROOT>/scripts/gate_repair_plan.py --help
   ```

   按该脚本当前参数和门禁产物运行修复计划；不要假设仓库文档中的旧参数仍然有效。
4. 只修改失败项要求的正文、状态或门禁产物，不得手工把 `passed` 改成 `true`。
5. 重新执行主 Skill 要求的完整章节闭环与门禁检查。只有新的 `gate_result.json` 显示通过，才解除阻断。
6. 报告失败原因、实际修复、复检结果和仍需用户决定的事项。

`/修复本章` 是原仓库中的工作流标签，不是 Codex 内建斜杠命令。在 Codex 中使用显示名“修复本章”或显式输入 `$novel-repair`。
