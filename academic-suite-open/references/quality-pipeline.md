# 论文质量流水线

按本次目标进入。整稿从当前阶段开始，复用已有证据，写齐后必做[初稿审查](draft-review.md)。收到完整评审任务先独立读稿并记录质疑，再读历史复核材料。评审不改原文，选题、实验、转投咨询和局部编辑各自止于用户指定范围。按稿型跳过无关项目，不强制运行一组代理或轮数。

## 研究到成稿

| 进入时机 | 应做的核查 | 留给下一阶段的依据 |
|---|---|---|
| 选题或新颖性判断 | 用[选题检验](../library/orchestra-research/brainstorming-research-ideas/GUIDE.md)提出更简单的解释，再查[最相近论文](../library/aris/novelty-check/GUIDE.md)。追查反例和优先权 | 可区分的研究问题、真实差异、能推翻贡献的观察 |
| 目标已知或考虑改投 | 按[目标初筛](../library/paperspine/journal-transfer/GUIDE.md)核对读者、稿型、已有缺陷与期刊差异。按[投稿要求](../library/orchestra-research/ml-submission-check/GUIDE.md)查本届官方来源 | 适配依据、硬性冲突、未核要求。未定目标可继续 |
| 新实验或补实验 | 按[判别实验设计](../library/aris/experiment-plan/GUIDE.md)明确失败信号，按[实验规范](experiment-policy.md)执行，走[实验审计](../library/aris/experiment-audit/GUIDE.md)。存量研究核实原记录，不倒填预设 | 划分、真值、预算、对照、负结果、计划与实际偏差 |
| 有结果或证明 | 实证按[结果到主张](../library/aris/result-to-claim/GUIDE.md)和[统计传递](../library/claude-scholar/evidence-propagation/GUIDE.md)写出可支持和不可支持的推断。理论走[证明检查](../library/aris/proof-checker/GUIDE.md)。综述和定性研究对照纳排、材料来源、反证及解释边界 | 每个核心主张的依据、限制与待核问题 |
| 写作与大修 | 以[贡献与章节](../library/paperspine/contribution/GUIDE.md)组织证据，[图文核对](../library/paperspine/figure-story/GUIDE.md)检查面板能否独立支撑论断。按[引用核验](../library/claude-scholar/citation-verification/GUIDE.md)分开确认来源和原文含义 | 原文位置、关键图表或证明、支撑文献及限定语 |

## 初稿后与返修时

以下核查并入同一次必审，按实际证据执行。审查中发现缺口时回到上表相应步骤，无需重新立项。

1. 从当前版本独立提取最强承诺，按[成稿反查](../library/aris/paper-claim-audit/GUIDE.md)找摘要新增的外推或缺乏证据的比较。用[复现审计](../library/research-workflow/audit-reproducibility/GUIDE.md)追到计算与全部展示位置。没有原数据时只报告已做到的核查层级。
2. 用[严谨性审查](../library/orchestra-research/rigor-reviewer/GUIDE.md)核对证据相关性、可证伪性、范围、连贯性、失败路径与方法。系列稿按题、样本实体和划分分别检验独立性。对可能改变结论且有分歧的意见做[争议复核](../library/paperjury/paperjury/GUIDE.md)，以证据裁决，不能用模型得分替代。
3. 复用稿外记录。最简一行可写为 `主张 ID｜稿件版本和展示位置｜原意、数据/证明/原文定位｜反证与边界｜判断和影响｜修复与验收条件｜复核状态`。同一 ID 可对应多处展示和多个输入。将已核事实、作者声称、待验证推断分开。
4. 返修先检查输入和稿件版本。数据或分析变化，重算受影响的比较、图表与解释。引理变化，重核依赖它的证明。目标变化，重核适配和文件要求。只改文字则对照原意、引用和呈现。冻结前仍要读回摘要、主结论和输出版本，防止新主张漏登。按[必审规则](draft-review.md)给出结论，依[交付规则](paper-delivery.md)完成规定的文件。仅审稿时保留待修状态。

## 两个本地检查工具

示例中的文件名须换成真实项目路径，脚本从套件目录定位。助手在工作区组织必要输入，现有等效记录可直接复用。脚本只需 Python 标准库，均不发送数据。

**跨组重叠。** 多稿共享数据、训练和测试可能交叉时，优先比较可靠实体 ID，再视需要按原文核对。每稿每个划分分别准备一份本地 UTF-8 CSV 普通文件。运行[交集检查](../scripts/check_overlap.py)时，列名相同给一个 `-c`，不同则按顺序重复。先确认 ID 属于同一命名体系。训练、调参、校准和测试分别比较。只有全库数据时，不能据此推算测试集交集。

```text
python -B scripts/check_overlap.py train.csv calibration.csv test.csv -c id --json
python -B scripts/check_overlap.py paper1.csv paper2.csv -c question -c prompt --mode text
```

ID 去首尾空白，text 另折叠连续空白，保留大小写与标点。列出缺失、非空唯一数、额外重复行、交集和双方占比。零分母记不可算。同题未必同解，重合本身不能证明泄漏，零交集也不能排除改写、同源变体或同一实体。

**修订时检查证据版本。** 对多文件多版本的研究，可将[空清单](evidence-map.csv)复制到项目根目录，按实际依赖填写。每行对应一个主张、一个展示位置和一个文件，路径须指向清单目录或其子目录下的普通文件。末列首次留空。示例行仅说明结构。

```csv
claim_id,location,path,sha256
C1,Abstract,results/paired.csv,
C1,Table 2,results/paired.csv,
C1,Table 2,analysis/paired.py,
```

用[指纹检查](../scripts/check_evidence.py)首次另存清单，改稿后核对旧清单。清单、旧版结果和复核记录留在项目内。

```text
python -B scripts/check_evidence.py evidence-map.csv --snapshot evidence-v1.csv
python -B scripts/check_evidence.py evidence-v1.csv --json
```

退出码 0 表示已建立或字节一致，1 表示文件变化或缺失，2 表示输入或读取失败。仅凭字节一致无法判断证据质量，也无法发现未登记项。已有指纹与文件不符或存在文件缺失时拒绝另存。先查变化的影响并完成复核，再在映射副本中清空已复核变动行的旧指纹，另存新版本，不得通过重建指纹消除未解决问题。

## 来源边界

六个固定版本的来源和许可见[来源说明](source-notices.md)。这里使用本地适配的检查方法，不触发上游自动更新、外部审稿、上传、付费运行或自动投稿。P-Accept 继续按[既有条件](draft-review.md)单独判断。不得把本地复核写成原版系统执行、认证或录用预测。
