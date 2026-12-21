# Reproducibility

From the repository root, the evidence audits use Python 3 and the standard library:

```bash
python3 -m unittest discover -s tests/retrieval -p 'test_regex_evidence_audit.py'
python3 -m src.analysis.strict_broad_proxy
python3 -m src.analysis.regex_evidence_audit
```

For the broader analysis, install dependencies from requirements.txt in a virtual environment and follow the exact commands in [analysis methodology](analysis_methodology_v2.md). Full retrieval requires authorized source texts. The frozen v0.3 retrieval tables and v2 analysis are distinct from v0.5 evaluation infrastructure.

Do not rename versioned inputs without updating code paths and verifying hashes. See [data guide](../data/README.md).
