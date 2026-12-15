# Academic Suite · 科研助手

[English](README.md) | **简体中文**

[安装](#安装) · [第一次使用](#第一次使用) · [功能一览](#功能一览) · [使用教程](#使用教程) · [离线工具](#离线工具) · [常见问题](#常见问题)

**在 Codex 里检查论文的每个重要结论有没有证据支持。** 你可以从一个选题、一张结果表或一篇完整初稿开始。助手会指出问题出在哪里、为什么影响结论，以及改完后怎样验证。

开源版提供 **1 个 Codex 技能、16 份中文指南和 3 个离线 Python 工具**。适用于实证研究、机器学习评测、数学证明、综述、论文写作与投稿前审查。

| 你手上有什么 | 建议从这里开始 |
|---|---|
| 只有一个想法 | [把想法变成可检验的问题](#选题与实验设计) |
| 有几张表，准备写摘要 | [检查结论是否超出数据](#第一次使用) |
| 实验已完成，准备写正文 | [把结果写成论文段落](#从结果表写到论文正文) |
| 初稿写完，准备投稿 | [完整初稿审查](#完整初稿审查) |
| 正在改稿，需要检查漏改的地方 | [追踪同一项结果的不同引用位置](#追踪结果文件的变化) |
| 只想用脚本核查自己的 CSV | [直接使用离线工具](#离线工具)，无需安装 Codex 技能 |

## 安装

**第一步**　[下载源码 ZIP](https://github.com/jiugui1/academic-suite/archive/refs/heads/main.zip) 并解压。进入能看到 `install.py`、`academic-suite-open/` 和 `examples/` 的文件夹。下文称它为**仓库根目录**。

**第二步**　选择一种安装方式。

### 手动安装

将整个 [academic-suite-open](academic-suite-open) 文件夹复制到 [Codex 用户技能目录](https://developers.openai.com/codex/skills/)。不要只复制 `SKILL.md`。仅使用指南可以跳过 Python 安装。

| 系统 | 安装后入口文件应位于 |
|---|---|
| Windows | `%USERPROFILE%\.agents\skills\academic-suite-open\SKILL.md` |
| macOS / Linux | `~/.agents/skills/academic-suite-open/SKILL.md` |

### 命令行安装

在仓库根目录打开终端。安装器和三个脚本只需要 **Python 3.10 或更高版本**，无需安装额外依赖。

**Windows PowerShell**

```powershell
py -3 install.py
py -3 install.py --verify
```

**macOS / Linux**

```sh
python3 install.py
python3 install.py --verify
```

看到 `OK. 40 release files verified` 表示当前版本的技能文件校验通过。安装器遇到同名目录会停止，更新方式见[常见问题](#常见问题)。

**第三步**　在 Codex 新对话里输入 `$academic-suite-open` 并选择该技能。如果列表未刷新，重启 Codex。只需要这一个入口，助手会按任务选择指南。

## 第一次使用

无需上传任何材料。把下面这段话直接发给 Codex，试着审查一句摘要。

```text
$academic-suite-open
只审查这句结论，不扩展成整稿评审。
摘要写着“方法 A 在准确率上稳定优于 B”。
同一测试集上的配对差 A−B 为 +0.6 个百分点，
95% 置信区间为 −0.1 到 +1.3 个百分点。
请说明证据能支持什么，给出可替换的句子，并指出还需要核实的条件。
```

**示例答复**

> 点估计偏向 A，但差值区间包含零。目前无法确认 A 稳定胜出，也无法据此认定两者等效。
>
> 建议改为“在该测试集上，A 与 B 的准确率差估计为 +0.6 个百分点（95% 置信区间为 −0.1 至 +1.3 个百分点）。”
>
> 下一步核对配对单位、区间估计方法，以及该比较是否在查看结果前确定。

这个例子只判断已有数字能支持的措辞。需要验证区间本身时，请提供逐例结果和计算方法。

## 功能一览

点击功能名称可直接读对应指南。只需要其中一项时，直接描述任务即可。也可以从[模块索引](academic-suite-open/references/catalog.md)查找英文模块名。

| 阶段 | 可以请助手做什么 | 预期产物 |
|---|---|---|
| 选题 | [从失败样例提炼问题](academic-suite-open/library/orchestra-research/brainstorming-research-ideas/GUIDE.md) | 可检验的假设、竞争解释与放弃条件 |
| 选题 | [比较最相近的已有工作](academic-suite-open/library/aris/novelty-check/GUIDE.md) | 原文位置、共同点、真实增量和仍待核实的优先权 |
| 设计 | [设计区分两种解释的最小实验](academic-suite-open/library/aris/experiment-plan/GUIDE.md) | 对照、指标、独立单位、预算与失败判据 |
| 实验 | [检查真值、划分、失败样本和计分](academic-suite-open/library/aris/experiment-audit/GUIDE.md) | 可能改变结果的口径差异与复算步骤 |
| 分析 | [判断结果能支持多强的结论](academic-suite-open/library/aris/result-to-claim/GUIDE.md) | 可用表述、证据不支持的说法及所缺检验 |
| 分析 | [把统计结果带入全文](academic-suite-open/library/claude-scholar/evidence-propagation/GUIDE.md) | 各处应保持一致的分母、单位、效应和不确定性 |
| 理论 | [逐步检查证明和引用条件](academic-suite-open/library/aris/proof-checker/GUIDE.md) | 首个缺口、可能反例与受影响的定理 |
| 写作 | [组织引言、贡献和结果](academic-suite-open/library/paperspine/contribution/GUIDE.md) | 研究问题与章节、方法、核心证据的对应表 |
| 图表 | [逐面板核对图表与文字](academic-suite-open/library/paperspine/figure-story/GUIDE.md) | 读图结论、缺失标注和超出图示的解释 |
| 文献 | [核对书目信息和引文原意](academic-suite-open/library/claude-scholar/citation-verification/GUIDE.md) | 出处、原文定位、支持程度和错引修正建议 |
| 审稿 | [从题名、摘要和主表反查结果](academic-suite-open/library/aris/paper-claim-audit/GUIDE.md) | 数字、比较级和范围用词的差异清单 |
| 审稿 | [从六个角度检查论证](academic-suite-open/library/orchestra-research/rigor-reviewer/GUIDE.md) | 最强反例、替代解释和关键证据缺口 |
| 审稿 | [评估相互冲突的审稿意见](academic-suite-open/library/paperjury/paperjury/GUIDE.md) | 支持与反对质疑的证据、判断和验收条件 |
| 返修 | [追踪分析输出和论文各处展示](academic-suite-open/library/research-workflow/audit-reproducibility/GUIDE.md) | 主张依赖的文件、复现程度和需要重查的位置 |
| 投稿 | [核对目标会议的当年要求](academic-suite-open/library/orchestra-research/ml-submission-check/GUIDE.md) | 匿名投稿与录用终稿的分阶段检查表 |
| 转投 | [评估新期刊适配性](academic-suite-open/library/paperspine/journal-transfer/GUIDE.md) | 目标读者、稿型、披露和附件的调整清单 |

## 使用教程

把示例中的文件名换成自己的文件。Codex 需要能读取相应文件，未提供的材料会限制可核验范围。完整流程见[论文质量流水线](academic-suite-open/references/quality-pipeline.md)。

### 选题与实验设计

提供研究问题、最接近的工作、可用数据和计算预算。没有实验结果时，先把候选解释写成能被检验的预测。

```text
$academic-suite-open
我想研究多次采样是否能提高模型解题准确率。新方法调用模型 5 次，
原基线只调用 1 次。请找出最强的替代解释，设计一个成本尽量低的对照。
列出需要固定的变量、核心指标和什么结果会让我放弃当前解释。
只设计实验，不运行训练。
```

有用的方案应包含同预算的简单采样基线。若优势在相同预算下消失，就需重新评估改进来自算法还是额外调用。

### 从结果表写到论文正文

将实验结果、图表和方法说明放在同一个项目中。若暂时没有自己的数据，可以用仓库里的 [results.csv](examples/results.csv) 试写一段。

```text
$academic-suite-open
请读取 examples/results.csv。A−B 表示两种方法的准确率差，单位为百分点，
lower_pp 和 upper_pp 是配对差的 95% 置信区间端点。
先列出每个字段能支持的说法，再写一段英文 Results 和一句英文图注草稿。
没有给出的样本量、检验方法和 p 值不要猜测，把缺失信息单列在稿外。
最后检查正文、图注中的方向、单位和置信区间是否一致。
```

正文可以写成下句。这里的点估计和区间来自示例表，指标含义和配对设计来自提示词。

> The estimated difference in accuracy between methods A and B was 0.6 percentage points (A − B, 95% CI −0.1 to 1.3 percentage points).

准备写整篇时，再提供研究问题、方法、最相近的工作和目标刊会。可以先要求助手列出“贡献 → 对照或证明 → 关键图表 → 结论边界”，确认每个主要论点都有依据后再扩写。

### 完整初稿审查

在使用本技能写出整篇初稿后，助手会主动进入[初稿审查](academic-suite-open/references/draft-review.md)。已有完整稿件也可直接送审。只请求审稿时，助手保留原稿。只润色一句或翻译一段时，审查范围限于指定内容。

| 可以提供的材料 | 对应的核查深度 |
|---|---|
| 主文、图表、附录 | 比对摘要和正文、数字、推导及结论范围 |
| 逐例结果、数据划分、评分脚本和配置 | 核查分母与独立性，具备条件时复算关键比较 |
| 参考文献、原文和补充材料 | 定位引用依据，识别错引、转引或证据缺口 |
| 目标刊会、年份和稿型 | 依当期官方要求检查适配度、匿名和附件 |

```text
$academic-suite-open
请评审 manuscript.pdf 和 supplement.pdf，结合 results.csv 核查主要结论。
先独立阅读，不参考我之前的评分。只审稿，不改动原文件。
按影响排序列出最重要的三个问题，每项给出位置、原主张、支持和反对
质疑的证据、最小修改、复查标准。区分实际复算、作者报告和未核验。
如果材料不足，请指出最值得补充的文件。
```

**一条审查记录可以这样写**（示例）

| 位置 | 发现 | 建议修改 | 如何验收 |
|---|---|---|---|
| 摘要末句、表 1 | 文中称“所有任务均提升”，任务 C 的点估计下降 | 核对指标方向，再按实际任务范围重写 | 逐项对照原始输出，摘要、表注和结论一致 |

整稿结论会说明可进入投稿准备、需要修订或应暂缓，以及仍未核查的内容。由同一个助手完成的复查应标明自审。

### 理论证明与文献核验

没有实验数据时，可直接交给助手定理、证明或待核对的段落。下面两条请求可分别使用。

> **证明检查**　`$academic-suite-open` 沿定理 2 的依赖顺序检查证明。逐处列出量词、正则条件及引用引理的前提。尝试构造退化情形，标出第一个无法推出下一步的位置，并说明它影响哪些结论。

> **引文检查**　`$academic-suite-open` 核对引言第 3 段与所附参考文献。把“文献确实存在”和“原文支持这句话”分开判断，给出页码、表号或原文位置。只看到摘要的地方请明确标注。

### 返修与投稿

> **审稿意见有分歧**　`$academic-suite-open` 对照 reviews.md、原稿和修订稿，合并同一根因的意见。对每条关键质疑分别列出支持与反对证据，给出成立、已反驳或待补证的判断。先做复核，不发送回复。

> **结果表已更新**　`$academic-suite-open` 以新版结果为准，检查摘要、正文、图表和补充中仍引用旧数值的位置。先列差异，再在副本上修改并核对单位、分母和不确定性。

> **准备转投**　`$academic-suite-open` 根据目标期刊最新作者指南，区分原稿的实质问题和格式差异。列出需要重写、需要补证和可以沿用的内容，附官方依据。不要替我投稿。

## 离线工具

可在没有 Codex 的电脑上单独运行。以下命令都从**解压后的仓库根目录**执行。`examples/` 是合成示例，安装器不会把它复制到技能目录。下文以 `python` 表示 Python 3.10+，Windows 可用 `py -3`，macOS 或 Linux 可用 `python3`。

### 检查样本重合

[check_overlap.py](academic-suite-open/scripts/check_overlap.py) 逐对比较两份或更多 UTF-8 CSV 中的非空唯一键，报告空值、重复行、交集和双方占比。

```sh
python academic-suite-open/scripts/check_overlap.py examples/train.csv examples/test.csv -c id --json
```

[训练组](examples/train.csv)与[测试组](examples/test.csv)各有 3 个唯一 ID，交集为 1，分别占 **33.33%**。输出只含统计量。请先确认 ID 属于同一命名体系，再判断相同样本是否确实跨越了训练和测试边界。

不同列名时按文件顺序重复 `-c`。例如第一份表用 `question`，第二份用 `prompt`，可以使用 `-c question -c prompt --mode text`。文本模式会合并连续空白，保留标点与大小写。零交集仍可能存在改写题或同源样本。

### 检查准确率与标准差

[check_accuracy.py](academic-suite-open/scripts/check_accuracy.py) 根据每轮题数和报告精度，检查均值与轮间标准差是否可能来自整数答对数。

```sh
python academic-suite-open/scripts/check_accuracy.py --n 40 --runs 3 --mean 75.0 --sd 2.5
```

三轮共需答对 **90 题**。按样本标准差计算，`[29, 30, 31]` 是一个可行组合。按总体标准差计算，找不到与这组报告值相容的组合。应先确认作者使用的口径。

仅适用于每轮题数相同、每题一次二值计分、各轮等权并在汇总后舍入的准确率。输入为百分制，保留 `75.0` 末尾的零。F1、标准误或变分母不适用。达到搜索上限表示尚未判定，算术相容也不能证明实验真实。

### 追踪结果文件的变化

[check_evidence.py](academic-suite-open/scripts/check_evidence.py) 解决的是“这个文件变了，论文哪些地方要重新核对”。先看[示例清单](examples/map.csv)，同一项结果在摘要和表 1 出现两次，因此登记两行。

```csv
claim_id,location,path,sha256
C1,Abstract,results.csv,
C1,Table 1,results.csv,
```

**1. 建立基线。** 在下载的示例副本中运行，清单会保存为 `examples/baseline.csv`。工具拒绝覆盖已有文件。

```sh
python academic-suite-open/scripts/check_evidence.py examples/map.csv --snapshot baseline.csv
python academic-suite-open/scripts/check_evidence.py examples/baseline.csv --json
```

**2. 模拟一次返修。** 在示例副本的 [results.csv](examples/results.csv) 中把 `0.6` 改为 `0.7`，保存后再次核对原基线。

```sh
python academic-suite-open/scripts/check_evidence.py examples/baseline.csv --json
```

**3. 读懂输出。** 第一次应看到 `ok`，改动后应看到 `needs_review`。`affected` 中会列出 `C1` 的 `Abstract` 和 `Table 1`。退出码 `1` 表示发现变化或缺失，`2` 表示输入或读取出错。没有变化时返回 `0`。

自己的项目可从[空白清单](academic-suite-open/references/evidence-map.csv)开始。文件路径相对于清单目录，不能越出该目录。先复核相关内容，再另存下一版基线。工具只检查已登记文件的字节变化，不能自动发现漏登的主张或判断结论是否正确。

## 常见问题

**没有代码和原始数据也能审稿吗？**  
可以检查论证、图文一致性、证明及部分汇总数字。需要底层数据的结论会保留为未核验。

**会自动上传论文、调用外部评审或预测录用率吗？**  
三个 Python 脚本在本地运行，不联网。Codex 和另行启用的服务各有数据处理方式。请先确认稿件保密要求。[P-Accept](https://github.com/mikutyan4/P-Accept) 属于可选的外部对照，需要独立安装、匹配的对照论文和获授权的后端。技能不会自动代投，也不保证录用。

**安装成功却找不到技能怎么办？**  
确认 `SKILL.md` 直接位于 `academic-suite-open/`，没有重复嵌套同名文件夹。新开对话或重启 Codex。若执行示例时报找不到文件，回到包含 `examples/` 的仓库根目录。

**如何更新或卸载？**  
将原有 `academic-suite-open` 文件夹移到技能扫描目录之外留作备份。更新时下载新版并重新安装，重新执行 `--verify`。卸载时移出该目录后重启 Codex 即可。校验只覆盖发布清单中的文件，不检查论文内容。

## 测试与来源

从仓库根目录运行离线测试，使用合成数据验证三项工具。

```sh
python -B -m unittest discover -s tests -v
```

本项目采用 [MIT 许可](LICENSE)。指南选取并适配了 ARIS、Orchestra AI Research Skills、PaperSpine、Claude Scholar、Pedro H. C. Sant’Anna 的研究工作流和 PaperJury 的方法。具体版本与原始许可见[来源说明](academic-suite-open/references/source-notices.md)。

欢迎[提交问题](https://github.com/jiugui1/academic-suite/issues)，请提供操作系统、Python 版本、最小合成样例以及预期和实际输出。请勿附上未公开的论文、敏感数据、审稿人身份或密钥。
