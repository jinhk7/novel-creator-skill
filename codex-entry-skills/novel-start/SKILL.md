---
name: novel-start
description: 初始化新的中文长篇小说项目。用户提出“一键开书”、开始一本新小说、根据题材和剧情种子建库，或需要生成首章准备文件时使用；这是 Novel Claude AI 在 Codex 中对应“一键开书”的原生入口。
---

# 一键开书

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，严格遵守其中的 Iron Law。
2. 读取 `../novel-claude-ai/references/user-guide.md` 中第一次开书的流程；需要参数细节时再读取 `../novel-claude-ai/references/command-playbook.md`。
3. 把用户在入口后附带的文字视为题材、书名、剧情种子或创作要求。信息不完整时，只补齐主 Skill 要求的五项确认，不要直接生成项目。
4. 区分两个根目录：
   - `SKILL_ROOT` 是 `../novel-claude-ai` 的绝对路径，用于访问脚本、模板和参考资料。
   - `PROJECT_ROOT` 是用户指定的小说项目目录；未指定时，在当前工作区内按书名创建目录。
5. 确认五项要素后，从任意当前目录执行：

   ```bash
   python3 <SKILL_ROOT>/scripts/novel_flow_executor.py one-click \
     --project-root <PROJECT_ROOT> \
     --title "<书名>" \
     --genre "<题材>" \
     --idea "<剧情种子>" \
     --target-audience "<目标读者>" \
     --writing-style "<写作风格>" \
     --core-taboo "<核心禁区>" \
     --automation-level "<手动|半自动|全自动>" \
     --target-words <目标总字数>
   ```

6. 检查命令退出状态和生成的 `00_memory/idea_seed.md`、`novel_plan.md`、知识库骨架及首章准备文件。失败时报告真实错误并修复，不得宣称已开书。
7. 成功后给出项目路径、已生成内容和下一步；下一步使用 `$novel-continue`。

`/一键开书` 是原仓库中的工作流标签，不是 Codex 内建斜杠命令。在 Codex 中使用显示名“一键开书”或显式输入 `$novel-start`。
