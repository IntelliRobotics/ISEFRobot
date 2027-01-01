# ISEFRobot

[简体中文](https://intellirobotics.github.io/ISEFRobot/) · [English](https://intellirobotics.github.io/ISEFRobot/en/)

机器人仿真研究与 Regeneron ISEF 参赛指南。对照参赛摘要、作者资料与获奖名单，了解如何验证虚拟机器人，并核对当届官方要求。

A bilingual guide to simulation-based robotics research for Regeneron ISEF. Explore project records, design repeatable experiments, and check the current competition rules.

Independent educational resource by IntelliRobotics. The [Society for Science international rules](https://www.societyforscience.org/isef/international-rules/) and applicable affiliated fair requirements govern participation.

## 阅读入口 · Start here

| 内容 | 简体中文 | English |
| --- | --- | --- |
| 项目与作者资料 | [案例库](https://intellirobotics.github.io/ISEFRobot/cases/) | [Project library](https://intellirobotics.github.io/ISEFRobot/en/cases/) |
| 2025–2026 | [获奖项目对照](https://intellirobotics.github.io/ISEFRobot/cases/awards/) | [Award comparison](https://intellirobotics.github.io/ISEFRobot/en/cases/awards/) |
| 建模与实验 | [仿真指南](https://intellirobotics.github.io/ISEFRobot/guide/) | [Research guide](https://intellirobotics.github.io/ISEFRobot/en/guide/) |
| 资格、审批、AI、展示 | [2027 参赛要求](https://intellirobotics.github.io/ISEFRobot/rules/) | [Competition rules](https://intellirobotics.github.io/ISEFRobot/en/rules/) |
| 原始来源与下载 | [资料索引](https://intellirobotics.github.io/ISEFRobot/resources/) | [Resources](https://intellirobotics.github.io/ISEFRobot/en/resources/) |

[中英文 PDF 与实验日志](https://intellirobotics.github.io/ISEFRobot/resources/#downloads) · [Bilingual PDFs and blank run log](https://intellirobotics.github.io/ISEFRobot/en/resources/#downloads)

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
- `components/` contains shared article fragments and original technical illustrations. `assets/` and `overrides/` customize Zensical's modern theme. The arm widget illustrates ideal planar reach only.
- `downloads/` contains three printable guides, each in Chinese and English, and a blank CSV run log. The guide uses AI-assisted research, writing and translation. Follow the [Society's rules](https://www.societyforscience.org/isef/international-rules/) for independent student work.
- The build stages both TOML configurations in `.working/`, creates the search indexes and verifies translation pairs, internal links, source parity and project coverage. The staging and output folders are generated.

## 发布 · Deployment

推送到 `main` 后，[Pages 工作流](https://github.com/IntelliRobotics/ISEFRobot/actions/workflows/pages.yml) 构建并检查两个语言版本。检查通过后部署到 GitHub Pages。

The Pages workflow runs on pushes to `main` or manual dispatch. It publishes only `site/ISEFRobot/` after the build and checks pass. The production base path is `/ISEFRobot/`.
