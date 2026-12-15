# Academic Suite

**English** | [简体中文](README.zh-CN.md)

[Install](#install) · [First review](#first-review) · [Features](#features) · [Tutorials](#tutorials) · [Offline tools](#offline-tools) · [FAQ](#faq)

**Check whether the evidence supports the claims in your paper.** Start with a research question, one results table or a complete manuscript. Ask Codex to locate the issue, explain how it affects the conclusion and tell you how to verify a revision.

The open edition includes **one Codex skill, 16 Chinese-language guides and three offline Python tools**. You can ask for the review in English. The workflow covers empirical studies, machine learning evaluations, mathematical proofs, literature reviews and submission preparation.

| What do you have? | Where to start |
|---|---|
| An idea and a possible confounder | [Design a comparison](#design-a-comparison) |
| A result to summarize in the abstract | [Review one sentence](#first-review) |
| Completed experiments | [Draft a results paragraph](#write-from-a-results-table) |
| A complete draft | [Review the manuscript](#review-a-complete-draft) |
| Updated results and an earlier draft | [Find the passages that need another look](#track-changes-to-evidence) |
| Local CSV files only | [Run the scripts](#offline-tools) without installing Codex |

## Install

[Download the source ZIP](https://github.com/jiugui1/academic-suite/archive/refs/heads/main.zip) and extract it. Find the folder containing `install.py`, `academic-suite-open/` and `examples/`. This is the **repository root** for every command below. Choose one installation method.

### Copy the folder manually

Copy the whole [academic-suite-open](academic-suite-open) folder into your [Codex user skills directory](https://developers.openai.com/codex/skills/). Keep the guides and scripts alongside `SKILL.md`. You can use the written guides without Python.

| System | Expected location of the entry file |
|---|---|
| Windows | `%USERPROFILE%\.agents\skills\academic-suite-open\SKILL.md` |
| macOS / Linux | `~/.agents/skills/academic-suite-open/SKILL.md` |

### Use the installer

Open a terminal at the repository root. The installer and tools use only the **Python 3.10+ standard library**.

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

Look for `OK. 40 release files verified` for this version. The installer stops if the destination already exists. See the [FAQ](#faq) for updates.

Start a new Codex conversation and select `$academic-suite-open`. If the list has not refreshed, restart Codex. The skill selects guides for the task, so there is no need to install each guide separately.

## First review

Try the following prompt without uploading a manuscript.

```text
$academic-suite-open
Review this sentence only. The abstract says, “A consistently outperforms B.”
On the same test set, the paired accuracy difference A−B is +0.6 percentage
points with a 95% confidence interval from −0.1 to +1.3 percentage points.
State what the evidence supports, suggest a replacement sentence and
identify what still needs checking. Reply in English.
```

**Example response**

> The point estimate favors A, but the interval includes zero. This comparison establishes neither consistent superiority nor equivalence.
>
> Suggested text — “On this test set, the estimated accuracy difference between A and B was +0.6 percentage points (95% CI −0.1 to +1.3 percentage points).”
>
> Check the unit of pairing, how the interval was constructed and whether the comparison was chosen before looking at the results.

This example checks wording against supplied numbers. To verify the interval itself, supply the paired observations and the estimation procedure.

## Features

Each feature links to the corresponding guide. Describe the task in your own words or use the names in the [module catalog](academic-suite-open/references/catalog.md).

| Stage | Task | What to expect |
|---|---|---|
| Ideas | [Frame a research question from a failure case](academic-suite-open/library/orchestra-research/brainstorming-research-ideas/GUIDE.md) | A testable hypothesis, an alternative and a stopping rule |
| Ideas | [Compare the closest prior work](academic-suite-open/library/aris/novelty-check/GUIDE.md) | Source locations, shared assumptions, genuine differences and open priority claims |
| Design | [Design a small experiment that distinguishes two explanations](academic-suite-open/library/aris/experiment-plan/GUIDE.md) | Controls, metrics, independent units, budget and failure criteria |
| Data | [Check labels, splits, failed trials and scoring](academic-suite-open/library/aris/experiment-audit/GUIDE.md) | Discrepancies that could change the result and how to recompute it |
| Analysis | [Calibrate claims to the results](academic-suite-open/library/aris/result-to-claim/GUIDE.md) | Defensible wording, stronger claims to avoid and the missing test |
| Analysis | [Carry statistics into the manuscript](academic-suite-open/library/claude-scholar/evidence-propagation/GUIDE.md) | Denominators, units, effects and uncertainty to preserve across sections |
| Theory | [Audit proof dependencies and assumptions](academic-suite-open/library/aris/proof-checker/GUIDE.md) | First unsupported step, possible counterexamples and downstream results |
| Writing | [Plan the paper around its contribution](academic-suite-open/library/paperspine/contribution/GUIDE.md) | A map linking questions to sections, methods and evidence |
| Figures | [Read each panel against its caption and text](academic-suite-open/library/paperspine/figure-story/GUIDE.md) | What the figure shows, missing labels and unsupported interpretations |
| Citations | [Verify bibliographic details and actual support](academic-suite-open/library/claude-scholar/citation-verification/GUIDE.md) | Source, passage, degree of support and proposed corrections |
| Review | [Trace claims back from the title, abstract and main tables](academic-suite-open/library/aris/paper-claim-audit/GUIDE.md) | Mismatches in numbers, comparisons and scope |
| Review | [Review the argument from six angles](academic-suite-open/library/orchestra-research/rigor-reviewer/GUIDE.md) | Counterexamples, alternatives and decisive gaps in evidence |
| Review | [Evaluate conflicting reviewer comments](academic-suite-open/library/paperjury/paperjury/GUIDE.md) | Evidence for and against each concern, a decision and a resolution criterion |
| Revision | [Trace analysis outputs to every presentation of a result](academic-suite-open/library/research-workflow/audit-reproducibility/GUIDE.md) | Source files, level of verification and places to revisit |
| Submission | [Check current venue requirements](academic-suite-open/library/orchestra-research/ml-submission-check/GUIDE.md) | Separate checks for anonymous submissions and camera-ready files |
| Transfer | [Assess fit for a new journal](academic-suite-open/library/paperspine/journal-transfer/GUIDE.md) | Changes to readership, article type, disclosures and submission files |

## Tutorials

Replace the sample filenames with files Codex can read. The material you supply determines how much can be verified. The [workflow guide](academic-suite-open/references/quality-pipeline.md) describes how the stages fit together.

### Design a comparison

Supply the proposed mechanism, closest prior work, available data and compute budget. Ask for a test that could overturn your explanation.

```text
$academic-suite-open
My method calls a model five times per problem. The original baseline calls
it once. I want to claim the method improves problem-solving accuracy.
Identify the strongest alternative explanation and propose the cheapest
comparison that could distinguish it. Specify what to hold fixed, the main
metric and a result that would change my interpretation. Plan only.
```

A useful plan includes a simple repeated-sampling baseline with the same budget. If the advantage disappears, reconsider how much of the gain can be attributed to the algorithm.

### Write from a results table

Keep your results, figures and method notes in the same project. You can try this prompt with [results.csv](examples/results.csv) in the repository.

```text
$academic-suite-open
Read examples/results.csv. A−B is the difference in accuracy between two
methods in percentage points. The lower_pp and upper_pp fields give the
endpoints of a paired 95% confidence interval.
Explain what the fields support, then draft a Results paragraph and a short
figure caption in English. List missing details separately. Do not invent
sample sizes, statistical tests or p-values. Check that the direction, units
and interval agree in the text and caption.
```

One possible sentence follows. The estimates come from the example table. The metric definition and pairing come from the prompt.

> The estimated difference in accuracy between methods A and B was 0.6 percentage points (A − B, 95% CI −0.1 to 1.3 percentage points).

For a full draft, supply the research question, methods, closest related work and intended venue. Start by asking which comparison or proof supports each contribution, where it appears in a figure or table and where the conclusion stops.

### Review a complete draft

When the skill finishes a complete first draft, it initiates a [draft review](academic-suite-open/references/draft-review.md). You can also bring an existing draft. A review-only request leaves the original untouched. A request to edit one sentence or translate a paragraph stays within that scope.

| Available material | Checks it enables |
|---|---|
| Main text, figures, tables and appendices | Compare claims, numbers, reasoning and scope across the paper |
| Per-item outputs, splits, scoring code and configuration | Check denominators and independence, then recompute key comparisons when feasible |
| Bibliography and cited papers | Locate supporting passages, conflicts and indirect citations |
| Target venue, year and article type | Check current requirements for fit, anonymity and supporting files |

```text
$academic-suite-open
Review manuscript.pdf and supplement.pdf against results.csv. Read the paper
before looking at previous scores. Leave all original files unchanged.
Rank the three most consequential issues. For each, give the location, claim,
evidence for and against the concern, smallest repair and verification step.
Distinguish recomputed results, author reports and unverified claims.
If something is missing, identify the file that would help most.
```

**Example review entry**

| Location | Finding | Proposed change | Verification |
|---|---|---|---|
| Abstract and Table 1 | The abstract claims gains on every task. The estimate drops on task C. | Confirm the metric direction and narrow the claim. | Check each row against the original output, then compare the abstract, caption and conclusion. |

The review should explain whether to proceed to submission preparation, revise or pause, and identify unresolved issues. A single assistant reviewing its own work should disclose that it performed a self-review.

### Check a proof or a citation

> **Proof** — `$academic-suite-open` Follow the dependencies of Theorem 2. Check quantifiers, regularity conditions and every cited lemma. Try a degenerate case. Identify the first unsupported step and which downstream claims depend on it.

> **Citations** — `$academic-suite-open` Compare paragraph 3 of the introduction with the attached sources. Check bibliographic identity and support for the claim separately. Give page or table numbers where possible. Flag sources for which you saw only an abstract.

### Revise or prepare a submission

> **Conflicting reviews** — `$academic-suite-open` Compare reviews.md with the original and revised drafts. Merge concerns with the same root cause. Weigh evidence on both sides and classify each major concern as supported, rebutted or unresolved. Do not send a reply.

> **Updated results** — `$academic-suite-open` Find old numbers in the abstract, body, figures and supplement. List discrepancies first. Edit a copy and recheck units, denominators and uncertainty.

> **Journal transfer** — `$academic-suite-open` Use the destination journal’s current author instructions to distinguish scientific issues from formatting changes. Identify what can be reused, rewritten or supported with further evidence. Cite the official requirements. Do not submit.

## Offline tools

These commands run independently of Codex. Work in the **extracted repository root**. The synthetic files in `examples/` stay in the repository when you install the skill. Substitute `py -3` on Windows or `python3` on macOS or Linux for `python` as needed. Human-readable messages are in Chinese. The overlap and evidence tools also support JSON.

### Compare samples

[check_overlap.py](academic-suite-open/scripts/check_overlap.py) compares pairs of UTF-8 CSV files by unique, nonempty keys. It reports missing values, duplicate rows, intersection size and the percentage of each group represented in the intersection.

```sh
python academic-suite-open/scripts/check_overlap.py examples/train.csv examples/test.csv -c id --json
```

The [training](examples/train.csv) and [test](examples/test.csv) groups each contain three unique IDs. One is shared, or **33.33% of each group**. The output contains counts and percentages only. Establish whether the IDs share a namespace and how the groups were used before drawing conclusions about leakage.

When headers differ, repeat `-c` in file order. For columns named `question` and `prompt`, use `-c question -c prompt --mode text`. Text mode collapses whitespace and preserves case and punctuation. It cannot detect all paraphrases or related examples.

### Check accuracy and standard deviation

[check_accuracy.py](academic-suite-open/scripts/check_accuracy.py) tests whether integer counts of correct answers can produce the reported mean and run-to-run standard deviation at the specified precision.

```sh
python academic-suite-open/scripts/check_accuracy.py --n 40 --runs 3 --mean 75.0 --sd 2.5
```

The runs require **90 correct answers in total**. With sample standard deviation, `[29, 30, 31]` is one feasible combination. No combination matches under population standard deviation. Confirm which convention the authors used.

This check assumes equally weighted runs, the same number of binary items per run and rounding after aggregation. Enter percentages and keep trailing zeros such as `75.0`. It does not apply to F1, standard errors or varying denominators. Reaching a search limit leaves the question unresolved. Arithmetic feasibility cannot establish authenticity.

### Track changes to evidence

[check_evidence.py](academic-suite-open/scripts/check_evidence.py) identifies registered manuscript locations that depend on a changed file. The [example map](examples/map.csv) registers two appearances of the same result.

```csv
claim_id,location,path,sha256
C1,Abstract,results.csv,
C1,Table 1,results.csv,
```

**1. Record a baseline.** Use a working copy of the examples. The first command creates `examples/baseline.csv` beside the input map and refuses to overwrite an existing file.

```sh
python academic-suite-open/scripts/check_evidence.py examples/map.csv --snapshot baseline.csv
python academic-suite-open/scripts/check_evidence.py examples/baseline.csv --json
```

**2. Simulate a revision.** Change `0.6` to `0.7` in your example copy of [results.csv](examples/results.csv), save it and check the same baseline again.

```sh
python academic-suite-open/scripts/check_evidence.py examples/baseline.csv --json
```

**3. Interpret the report.** The first check should return `ok`. The second should return `needs_review` with both `Abstract` and `Table 1` under `affected` for `C1`. Exit code `1` means changed or missing evidence, `2` means an input or read error and `0` means a match on verification.

For your own project, start with the [blank map](academic-suite-open/references/evidence-map.csv). Paths are relative to the map and must remain within its directory tree. Recheck the affected passages before saving a new baseline. The tool detects byte changes in registered files. It cannot discover unregistered claims or determine whether a conclusion is correct.

## FAQ

**Can I request a review without code or raw data?**  
Yes. The skill can assess reasoning, consistency, proofs and some aggregate figures. Claims that depend on missing data stay unverified.

**Does the skill upload papers or predict acceptance?**  
The three scripts run offline. Codex and optional services have their own data practices. Respect confidentiality requirements. [P-Accept](https://github.com/mikutyan4/P-Accept) is an optional external comparison requiring separate installation, suitable reference papers and an authorized backend. The skill does not automatically submit a paper or guarantee acceptance.

**What if Codex cannot find the skill?**  
Check that `SKILL.md` sits directly inside `academic-suite-open/`, with no duplicate nesting. Start a new conversation or restart Codex. If a command cannot find the examples, return to the repository root.

**How do I update or uninstall?**  
Move the existing `academic-suite-open` folder outside the scanned skills directories as a backup. To update, download the new version, install it and run `--verify`. To uninstall, leave the folder outside those directories and restart Codex. Verification covers the listed release files only.

## Tests and credits

Run the tests from the repository root. They exercise the three tools with synthetic data.

```sh
python -B -m unittest discover -s tests -v
```

[MIT License](LICENSE). The guides adapt selected methods from ARIS, Orchestra AI Research Skills, PaperSpine, Claude Scholar, Pedro H. C. Sant’Anna’s research workflow and PaperJury. See [sources and licenses](academic-suite-open/references/source-notices.md) for the pinned revisions and copyright notices.

To [report an issue](https://github.com/jiugui1/academic-suite/issues), include your operating system, Python version, a minimal synthetic example and the expected and observed output. Keep unpublished papers, sensitive data, reviewer identities and secrets out of public issues.
