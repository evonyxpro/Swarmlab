# SwarmLab

Distributed multi-agent grid exploration comparing local frontier selection with independent random walks under identical simulated conditions.

## Status
Validated initial research prototype. Synthetic simulation only; no field validation or peer-reviewed claims.

## Reproduce
Run `python experiment.py` with Python 3.10+ (standard library only).
Run `python -m unittest discover` for tests.

AI-assisted development; intended for hands-on review and extension by the portfolio owner.

## Interactive demonstration
Run `python demo.py` and open http://localhost:8000. The dashboard executes the actual Python experiment and displays its metrics. No external dependencies.

## Architecture
```mermaid
flowchart LR
 A[Seeded simulation] --> B[Baseline and proposed algorithm]
 B --> C[Evaluation metrics]
 C --> D[JSON results]
 D --> E[Local dashboard]
```

## Research documentation
[Experimental methodology and limitations](docs/methodology.md)

## Validation
[GitHub Actions](https://github.com/evonyxpro/Swarmlab/actions) runs tests and saves benchmark results. Initial validation passed; subsequent changes require their own checks.
