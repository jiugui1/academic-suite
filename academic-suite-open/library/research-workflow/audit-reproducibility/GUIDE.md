# 复核主张、分析输出和各处展示

按主张编号建立双向对应。纵向从稿件数字或图形回到脚本、参数、输入数据和原始结果。横向把同一结果在摘要、正文、表格、图注、补充材料和对外摘要中的全部出现位置列出。一个编号可依赖多个证据文件，一个文件可影响多个编号。

1. 记录 `主张 ID｜展示位置与原意｜原始文件与行/列｜生成命令和环境｜筛选与分母｜换算式与显示精度｜结果`。先独立抽取文稿数字和实际输出，再按指标、对象、版本和对照匹配。先核单位与方向，然后根据原始精度与舍入规则判断。不能用宽容差吸收口径变化。
2. 区分核对一致、矛盾、差异已解释、缺少匹配项。解释需写明转换和复算依据。多个差异有同一理由时查上游共同原因，重读整段摘要以免局部修补漏改。修复后重新查所有展示位置。
3. 多文件或多轮修订按[流水线的版本检查](../../../references/quality-pipeline.md)使用本地指纹表。它只检查登记文件的字节变化，不解析论文、验证数值或替代独立复算。
4. 真正的复现需按[实验规范](../../../references/experiment-policy.md)在隔离工作路径用已核实的输入重建关键结果，核对附件能否独立找到入口、依赖、版本、运行顺序及预期输出。分别报告已重跑、存档复算、静态检查、未验证。

---

Pedro H. C. Sant’Anna Research Workflow 本地适配版 · [上游方法](https://github.com/pedrohcgs/claude-code-my-workflow/blob/fe7077463c06e6d1572bb6c13d1b00525a4ff28e/.claude/skills/audit-reproducibility/SKILL.md) · [passport-template.yaml](https://github.com/pedrohcgs/claude-code-my-workflow/blob/fe7077463c06e6d1572bb6c13d1b00525a4ff28e/templates/passport-template.yaml) · [summary-parity.md](https://github.com/pedrohcgs/claude-code-my-workflow/blob/fe7077463c06e6d1572bb6c13d1b00525a4ff28e/.claude/rules/summary-parity.md) · [MIT 许可](../LICENSE) · [流水线](../../../references/quality-pipeline.md)
