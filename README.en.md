# Academic Suite

A Chinese-language Codex skill for research design and manuscript review. The 16 guides connect hypotheses to tests, results to claims and reviewer objections to verifiable changes. The skill reviews a complete first draft before final delivery. Narrow editing requests stay narrow.

## Install

Download and unpack the repository. In the folder containing `install.py`, run the following with Python 3.10 or newer.

```sh
python3 install.py
python3 install.py --verify
```

On Windows use `py -3`. The offline installer checks the release files and stops if the destination exists. You can also copy [academic-suite-open](academic-suite-open) to `~/.agents/skills/`. Start a new Codex conversation and try this prompt.

> Use $academic-suite-open. Review the supplied draft without editing it. For each major concern, locate the evidence, look for a counterexample and specify the smallest change that would resolve it. Distinguish reproduced results from unverified statements.

## What the tools can establish

- `check_overlap.py` compares unique nonempty keys across local CSVs. Exact matches need interpretation. A zero intersection cannot rule out paraphrases.
- `check_accuracy.py` checks whether a rounded percentage and optional standard deviation are feasible for equal-sized, equally weighted runs of binary items. It reports sample and population standard deviations separately. A search limit leaves the question unresolved.
- `check_evidence.py` maps claims and manuscript locations to local file hashes. Its verification exit codes are 0 for a match, 1 for changed or missing inputs and 2 for input errors. A matching hash says nothing about scientific validity.

See the [worked commands](README.md), [catalog](academic-suite-open/references/catalog.md) and [attributions](academic-suite-open/references/source-notices.md). Run `python3 -B -m unittest discover -s tests -v` for the offline tests. Tests and examples use synthetic data. The Python tools use only the standard library. Codex and optional external services have their own privacy and network requirements. Keep unpublished material and credentials out of public issues.
