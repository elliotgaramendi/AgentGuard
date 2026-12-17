# Dataset sources

## CLINC150

- Repository: https://github.com/clinc/oos-eval
- Revision: `828f8093932c8fe6ca7936c3d2e52903b1c523de`
- Paper: https://aclanthology.org/D19-1131/
- License: https://github.com/clinc/oos-eval/blob/828f8093932c8fe6ca7936c3d2e52903b1c523de/LICENSE
- Local original files: `raw/clinc150/agentguard-clinc-full.json`, `raw/clinc150/agentguard-clinc-plus.json`, and `raw/clinc150/agentguard-clinc-domains.json`.
- Original paths: `data/data_full.json`, `data/data_oos_plus.json`, and `data/domains.json` in the revision above. Local filenames were changed; file contents were preserved.
- Inventory and SHA-256: [CLINC150 review](../docs/architecture/clinc150.md).
- Rebuild the preliminary inventory from the repository root: `python3 scripts/consolidate_clinc.py`.
- The inventory requires further review before training. It does not assign final labels or experimental splits.

## PIGuard

- Repository: https://github.com/leolee99/PIGuard
- Dataset directory: https://github.com/leolee99/PIGuard/tree/main/datasets
- Paper: https://aclanthology.org/2025.acl-long.1468/
- Status: candidate source. Internal provenance, revisions, and licenses require review before use.
- The published `valid.json` contains objects with `prompt`, `label`, and `source` fields. The remaining files and internal sources need independent inspection.

Source texts are untrusted data. Preserve original files and document transformations separately. Include datasets in Git according to the project owner's decision and verify each source's redistribution terms.
