---
name: novel-continue
description: 继续现有中文长篇小说项目并完成下一章闭环。用户提出“继续写”、续写下一章、按新剧情方向推进，或要求恢复中断的小说项目时使用；这是 Novel Claude AI 在 Codex 中对应“继续写”的原生入口。
---

# 继续写

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，严格遵守章节闭环、剧情配额和门禁规则。
2. 确认小说 `PROJECT_ROOT`。优先使用用户指定路径；否则在当前工作区查找包含 `00_memory/novel_state.md` 的唯一项目。存在多个候选时再询问用户。
3. 将用户附带文字作为本章剧情方向。没有方向且项目不是全自动模式时，按主 Skill 给出 2–3 个紧贴当前大纲的选择。
4. 把相邻的 `../novel-claude-ai` 解析为绝对 `SKILL_ROOT`，从任意当前目录执行：

   ```bash
   python3 <SKILL_ROOT>/scripts/novel_flow_executor.py continue-write \
     --project-root <PROJECT_ROOT> \
     --query "<本章剧情方向>"
   ```

5. 读取执行结果与门禁产物。必须完成记忆更新、一致性检查、节奏审查、风格校准、校稿、门禁检查和索引同步；`gate_result.json` 未通过时停止，并转入 `$novel-repair`。
6. 成功后报告章节文件、门禁结果、状态更新和下一章待办，不要把分析或审核说明混入正文。

`/继续写` 是原仓库中的工作流标签，不是 Codex 内建斜杠命令。在 Codex 中使用显示名“继续写”或显式输入 `$novel-continue`。
