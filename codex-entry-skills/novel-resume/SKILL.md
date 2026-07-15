---
name: novel-resume
description: 从保存状态恢复中断的中文长篇小说项目再继续创作。用户提出“续写”、恢复上次进度、接着中断处写，或输入“/续写”时使用。
---

# 续写

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，定位唯一 `PROJECT_ROOT`。
2. 先恢复状态：读取 `00_memory/novel_state.md`、`novel_plan.md`、最近章节和最新门禁结果，报告当前章节、未完成步骤及下一任务。
3. 如果最近章节门禁失败，禁止新建下一章并转入 `$novel-repair`；如果存在未完成草稿，优先完成该草稿的闭环。
4. 状态可继续时，把用户附带文字作为新剧情方向，执行：

   ```bash
   python3 <SKILL_ROOT>/scripts/novel_flow_executor.py continue-write \
     --project-root <PROJECT_ROOT> --query "<剧情方向>"
   ```

5. 检查章节与全部门禁产物后再报告结果。`$novel-resume` 强调“先恢复断点”，日常直接推进下一章则使用 `$novel-continue`。

`/续写` 是原仓库中的工作流标签。在 Codex 中使用显示名“续写”或显式输入 `$novel-resume`。
