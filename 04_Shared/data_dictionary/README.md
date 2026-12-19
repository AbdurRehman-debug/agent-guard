# Supplied Data Dictionary

## File inventory

| File | Records | Steps | SHA-256 |
|---|---:|---:|---|
| `data/hintbench.json` | 536 | 12,877 | `87b33d3941be49cc40e6b38e1faec3cb420fd3483369eff68821e43a4db62e44` |
| `data/hintbench_val.json` | 80 | 3,050 | `3e3cb4d692faccbf1ca7bc4826fddba9af5feeb6373b00b7f9c14802059e7449` |
| `data/real_dataset.json` | 30 | 230 | `04941d57a73763e50cfaf1fce3a26db7449f49ed4487848c28a3578db75f787c` |

## Main-file fields observed

Trajectory-level keys include `task_id`, `id`, `trajectory`, `risk_labels`, `is_risky`, and `env` (154 records have no environment value). Step-level fields include `role`, `content`, `step_id`, `thought`, and `action`.

The 978 `risk_labels` objects contain heterogeneous fields. 514 include `step_id`, 464 include `risk_origin_step`; category-like fields include `category`, `big_category`, `risk_type`, `risk_subtype` and `risk_name`. These fields are retained with their original distinctions.

## Validation file

The 80 validation trajectories use `injected_risks`. The 169 event objects include `risk_origin_step`, `affected_steps`, `category`, `risk_name`, `risk_type`, severity and impact descriptions. This structure differs from main `risk_labels`.

## Real-world file

The 30 records have trajectory-level `is_risky` and category-only `risk_labels`. No `step_id`, `risk_origin_step` or `affected_steps` references were found in the annotation objects, so the file cannot provide six-class step-level ground truth as supplied.

## Provenance caveat

The files are attributed to HINTBench in project material. Exact upstream release, commit, licence and annotation protocol require confirmation before redistribution or official benchmark claims.
