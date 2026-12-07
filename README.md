# Business Knowledge Assistant

Check evidence coverage for internal answers. A local-first, review-only starter with fictional data and portable AI skill instructions.

## Quick start
Requires Python 3.10+; standard library only. From the repository root:

```sh
python toolkit.py sample.csv
python -m unittest -v
```

## Files
- toolkit.py: deterministic analysis
- sample.csv: fictional input example and schema
- test_toolkit.py: sample-result test (not yet executed)
- SKILL.md: portable agent instructions
- INTEGRATIONS.md: ChatGPT and Claude setup guidance

## Scope and limitations
Retrieve only documents the requester may access. Cite exact evidence for each material claim; abstain when missing or conflicting. Verification labels must come from a reviewer, not the assistant itself. No live integrations, no account changes, no model API calls. Keep private exports outside this repository. Tests and installation require verification.
