# ISEFRobot

[简体中文](https://intellirobotics.github.io/ISEFRobot/) · [English](https://intellirobotics.github.io/ISEFRobot/en/)

机器人仿真研究与 Regeneron ISEF 参赛指南。对照参赛摘要、作者资料与获奖名单，了解如何验证虚拟机器人，并核对当届官方要求。

A bilingual guide to simulation-based robotics research for Regeneron ISEF. Explore project records, design repeatable experiments, and check the current competition rules.

Independent educational resource by IntelliRobotics. The [Society for Science international rules](https://www.societyforscience.org/isef/international-rules/) and applicable affiliated fair requirements govern participation.

## 阅读入口 · Start here

| 内容 | 简体中文 | English |
| --- | --- | --- |
| 项目与作者资料 | [案例库](https://intellirobotics.github.io/ISEFRobot/cases/) | [Project library](https://intellirobotics.github.io/ISEFRobot/en/cases/) |
| 七个问题 | [案例解析 · 对照阅读](https://intellirobotics.github.io/ISEFRobot/analysis/) | [Compare cases](https://intellirobotics.github.io/ISEFRobot/en/analysis/) |
| 01 · ETSD040 | [自动驾驶](https://intellirobotics.github.io/ISEFRobot/analysis/2026-etsd040/) | [Autonomous driving](https://intellirobotics.github.io/ISEFRobot/en/analysis/2026-etsd040/) |
| 02 · ROBO055 | [火箭自主着陆](https://intellirobotics.github.io/ISEFRobot/analysis/2023-robo055/) | [Rocket landing](https://intellirobotics.github.io/ISEFRobot/en/analysis/2023-robo055/) |
| 2025–2026 | [获奖项目对照](https://intellirobotics.github.io/ISEFRobot/cases/awards/) | [Award comparison](https://intellirobotics.github.io/ISEFRobot/en/cases/awards/) |
| 建模与实验 | [仿真指南](https://intellirobotics.github.io/ISEFRobot/guide/) | [Research guide](https://intellirobotics.github.io/ISEFRobot/en/guide/) |
| 资格、审批、AI、展示 | [2027 参赛要求](https://intellirobotics.github.io/ISEFRobot/rules/) | [Competition rules](https://intellirobotics.github.io/ISEFRobot/en/rules/) |
| 原始来源与下载 | [资料索引](https://intellirobotics.github.io/ISEFRobot/resources/) | [Resources](https://intellirobotics.github.io/ISEFRobot/en/resources/) |

[中英文 PDF 与实验日志](https://intellirobotics.github.io/ISEFRobot/resources/#downloads) · [Bilingual PDFs and blank run log](https://intellirobotics.github.io/ISEFRobot/en/resources/#downloads)

## 项目故事 · Project stories

点击案例卡片、学科表中的展位号或项目名称，就能阅读研究动机、方案、实验结果与局限。案例库收录 32 项，22 类学科实例中有一项与案例库重合，共 53 个独立项目。每篇均有中英文版本及官方摘要链接。

Open a card or a category example for its research question, design choices, evidence and limitations. The 32 project cards and 22 category examples share one project, giving 53 distinct bilingual stories. Each links to the original ISEF abstract.

| 项目 | 中文 | English |
| --- | --- | --- |
| DroneSuite | [无地图导航](https://intellirobotics.github.io/ISEFRobot/projects/2026-robo040t/) | [Navigation without a map](https://intellirobotics.github.io/ISEFRobot/en/projects/2026-robo040t/) |
| MyoAssist | [外骨骼助力](https://intellirobotics.github.io/ISEFRobot/projects/2025-robo045/) | [Exoskeleton assistance](https://intellirobotics.github.io/ISEFRobot/en/projects/2025-robo045/) |
| CEDA | [双机协作](https://intellirobotics.github.io/ISEFRobot/projects/2026-robo039/) | [Coordinating two drones](https://intellirobotics.github.io/ISEFRobot/en/projects/2026-robo039/) |
| ROBO055 | [火箭自主着陆 · 海报与分组结果](https://intellirobotics.github.io/ISEFRobot/projects/2023-robo055/) | [Precision landing · poster and test results](https://intellirobotics.github.io/ISEFRobot/en/projects/2023-robo055/) |

## 本地预览 · Local preview

使用 Python 3.12 与 [Zensical](https://github.com/zensical/zensical)。在已激活的虚拟环境中，从仓库根目录运行以下命令。

Use Python 3.12 with an activated virtual environment. Run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python scripts/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

打开 [中文首页](http://127.0.0.1:8000/ISEFRobot/) 或 [English home](http://127.0.0.1:8000/ISEFRobot/en/)。内容修改后重新运行构建命令。Rebuild after editing.

## 内容维护 · Editing

- `docs/zh` and `docs/en` contain matching Markdown articles. Keep paths, explicit anchor IDs and primary sources aligned.
- `data/projects.json` contains bilingual records. Match year, booth and official abstract. Keep category placement in `rank`, special-only recognition in `special` and both empty when no prize was found. Evidence labels summarize the reported evaluation, independent of awards.
- For a seven-question case analysis, set `analysis` to the next reading order number on the project, add matching Markdown pages under `docs/{zh,en}/analysis/` and link each section from both analysis indexes. List each case in both Zensical navigation files. Keep the original words, source links and page numbers together. The ETSD040 pages share the original material links from `data/projects.json`.
- `assets/robo055/` holds original images embedded in Timucin Erbas’s [ISEF poster](https://drive.google.com/file/d/1SIXpKnjW8AhbYm0DQfeC_DJ_McsEjdjv/view?usp=sharing) and [report](https://drive.google.com/file/d/1duhSpTk3BRFQ1FhBNsOgwMAA4MUfKMcx/view?usp=sharing) (p. 25, details of Figs. 16 and 17). The [landing ellipse graphic](https://science.nasa.gov/photojournal/mars-probe-landing-ellipses/) is by NASA/JPL-Caltech. The bilingual captions and credits are in `components/rocket-figures.html`.
- `data/examples.json` adds records used only by the category table. Every project has a corresponding `data/stories/<year>-<booth>.json` file with a title, opening, design, findings, takeaway and two related project IDs. Use lowercase booth codes in filenames. Optional charts name the measurement, scale, values and provenance. Keep numerical claims and scope consistent across languages.
- `scripts/stories.py` creates static article pages at `projects/<year>-<booth>/` and links search results directly to them. The build checks coverage across the library, category examples, search and language pairs.
- `components/` contains shared article fragments and original technical illustrations. `assets/` and `overrides/` customize Zensical's modern theme. The arm widget illustrates ideal planar reach only.
- `downloads/` contains four printable guides, each in Chinese and English, and a blank CSV run log. The two Table 19 CSV downloads are generated from the counts in `data/stories/2023-robo055.json` at build time. The guide uses AI-assisted research, writing and translation. Follow the [Society's rules](https://www.societyforscience.org/isef/international-rules/) for independent student work.
- The build stages both TOML configurations in `.working/`, creates the search indexes and verifies translation pairs, internal links, source parity and project coverage. The staging and output folders are generated.

## 发布 · Deployment

推送到 `main` 后，[Pages 工作流](https://github.com/IntelliRobotics/ISEFRobot/actions/workflows/pages.yml) 构建并检查两个语言版本。检查通过后部署到 GitHub Pages。

The Pages workflow runs on pushes to `main` or manual dispatch. It publishes only `site/ISEFRobot/` after the build and checks pass. The production base path is `/ISEFRobot/`.
