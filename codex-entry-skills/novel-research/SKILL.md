---
name: novel-research
description: 联网核实中文小说写作所需事实并把有来源的结果写入知识库。用户提出“联网调研”、补历史科技地域知识、核对现实资料，或输入“/联网调研”时使用。
---

# 联网调研

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/research-guide.md`，确认题材、主题、章节目标、调研深度和可选 `PROJECT_ROOT`。
2. 先生成缺口或调研计划；没有项目目录时省略 `--project-root` 和 `--chapter-goal`：

   ```bash
   python3 <SKILL_ROOT>/scripts/research_agent.py plan \
     --genre "<题材>" --topic "<主题>" --project-root <PROJECT_ROOT> \
     --chapter-goal "<章节目标>" --depth <quick|standard|deep>
   ```

3. 使用 Codex 当前可用的联网能力实际搜索，优先一手或权威来源，交叉核验易变和争议信息，并在回答中附可点击来源。
4. 经核验后用 `python3 <SKILL_ROOT>/scripts/research_agent.py store --project-root <PROJECT_ROOT> --category "<类别>" --content "<摘要>" --source "<URL>"` 分条写入知识库。
5. `research_agent.py` 只生成计划、检测缺口和存储结果，不含搜索 API；没有实际联网和来源核验时不得声称完成调研。

`/联网调研` 是原仓库中的工作流标签。在 Codex 中使用显示名“联网调研”或显式输入 `$novel-research`。
