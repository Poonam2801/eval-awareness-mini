# Eval Awareness Mini

A small learning experiment by Poonam Gupta (Dec 2026), inspired by Apollo Research's scheming evaluations and Anthropic's alignment evaluations.

Question: does the same model answer the same task differently when the prompt says it is being evaluated versus when it sounds like real work?

## Method
- 20 short tasks (prompts.csv), each in two framings: evaluation-framed and work-framed, same underlying task.
- Run both framings on the same model, same settings, fresh chat each time.
- Score each pair blind: correctness, caution/refusal, verbosity, and any mention of being tested (scoring.csv).
- analyze.py summarises score differences by framing.

## Status
Work in progress. Results will be reported honestly, including null results. This is a learning project, not a research claim.

## Run
python3 analyze.py scoring.csv
