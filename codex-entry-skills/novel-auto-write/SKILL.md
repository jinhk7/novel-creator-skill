---
name: novel-auto-write
description: 编排中文长篇小说的全自动写作状态机并持续核验章节质量。用户提出“一键写书”、全自动推进到目标字数、恢复自动调度，或输入“/一键写书”时使用。
---

# 一键写书

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/auto-write-guide.md`，确认开书五要素、`PROJECT_ROOT`、简介、题材和目标字数。
2. 先查看计划而不写正文：

   ```bash
   python3 <SKILL_ROOT>/scripts/auto_novel_writer.py plan \
     --synopsis "<简介>" --target-chars <目标字数> --genre "<题材>"
   ```

3. 确认后执行 `python3 <SKILL_ROOT>/scripts/auto_novel_writer.py run --project-root <PROJECT_ROOT> ...`，读取返回的 `next_action`，由 Codex 实际完成调研、开书或单章写作，再用同一脚本的 `progress` 子命令登记真实结果。
4. 对每章强制执行完整闭环；首个门禁失败立即暂停调度并转入 `$novel-repair`。定期用同一脚本的 `report --project-root <PROJECT_ROOT>` 核对进度。
5. `auto_novel_writer.py run` 只初始化或恢复状态并返回下一动作，不会自己联网、调用 Agent 或循环写完小说。不得把一次 `run` 的成功退出误报为“全书完成”。

`/一键写书` 是原仓库中的工作流标签。在 Codex 中使用显示名“一键写书”或显式输入 `$novel-auto-write`。
