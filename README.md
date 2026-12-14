# Academic Suite · 科研助手

**A Codex skill for checking the evidence behind a paper, from the first hypothesis to the last revision.**

一套面向科研写作与预审的 Codex 技能。用 16 份中文指南和 3 个本地工具，把研究问题、原始证据、稿件表述和修订记录对应起来。可以只审一个结论，也可以审整篇论文。完整初稿写齐后，助手主动做一次实质审查。

[安装](#安装) · [快速开始](#快速开始) · [全部指南](academic-suite-open/references/catalog.md) · [English](README.en.md) · [来源和许可](academic-suite-open/references/source-notices.md)

## 示例

> 这组配对差是 +0.6 个百分点，95% 置信区间为 −0.1 到 +1.3 个百分点。能否在摘要中说新方法稳定胜出？

点估计为正，但区间覆盖零。可以报告差值及其不确定性，尚不足以支持“稳定胜出”。该区间也不能直接证明等效。助手会继续核对差值的计算单位、配对方式和比较条件，指出摘要与主表中需要同步限定的地方。

这是一个演示案例。工具不会给出投稿命中率，也不能代替同行评审。

## 安装

从 GitHub 选择 **Code → Download ZIP** 并解压。在包含 `install.py` 的目录运行以下命令。安装器和核查工具使用 Python 3.10+ 标准库。

```sh
python install.py
python install.py --verify
```

Windows 可将 `python` 换成 `py -3`，macOS 与 Linux 可用 `python3`。默认安装至 `~/.agents/skills/academic-suite-open`，遇到同名目录会停止。也可以直接把整个 [academic-suite-open](academic-suite-open) 目录复制到 [Codex 的技能目录](https://developers.openai.com/codex/skills/)。在新对话里使用 `$academic-suite-open`。若列表没有刷新，重启 Codex。

## 快速开始

| 当前工作 | 可以直接发给 Codex 的请求 |
|---|---|
| 选题 | 使用 $academic-suite-open，找出最接近这项贡献的已有工作，设计一个能区分两种解释的实验。 |
| 审稿 | 使用 $academic-suite-open，独立评审这篇稿件。按风险定位证据，列出反例、最小修复和复查标准，不改原文。 |
| 理论证明 | 使用 $academic-suite-open，沿引理依赖检查量词、适用条件和极端情形，指出第一个影响主定理的缺口。 |
| 修订 | 使用 $academic-suite-open，核对变动后的结果文件，并追查受影响的主张、图表和摘要。 |

## 三个离线工具

从仓库根目录运行。前两条命令使用随附的合成数据。

```sh
python academic-suite-open/scripts/check_overlap.py examples/train.csv examples/test.csv -c id --json
python academic-suite-open/scripts/check_accuracy.py --n 40 --runs 3 --mean 75.0 --sd 2.5
python academic-suite-open/scripts/check_evidence.py examples/map.csv --snapshot baseline.csv
python academic-suite-open/scripts/check_evidence.py examples/baseline.csv --json
```

- **样本交集**　示例中两组各有 3 个唯一 ID，交集为 1。可用 `--mode text` 折叠连续空白。匹配不等于数据泄漏。
- **准确率复核**　若每轮等权且题数相同，检查报告值能否由整数答对数产生。示例在样本标准差口径下有解。不能据此证明数据真实。
- **结果版本追踪**　首次创建清单后，修改示例结果再检查。脚本会报告受影响的登记位置。指纹只反映字节变化。程序不会覆盖已创建的清单。

## 验证与隐私

```sh
python -B -m unittest discover -s tests -v
```

三个脚本均不联网。Codex 本身及另外选择的文献检索、模型或在线服务有各自的数据处理方式。请遵守所在机构与目标刊会的保密要求。不要将未公开稿件、数据或密钥放入公开仓库或议题。

本项目保留六个上游项目的 MIT 许可和具体来源。开源范围为研究与论文质量检查核心。完整方法见[论文质量流水线](academic-suite-open/references/quality-pipeline.md)。欢迎通过不含真实作者或受限数据的最小实例反馈问题。
