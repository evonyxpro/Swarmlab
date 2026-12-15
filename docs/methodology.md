# Research methodology

## Research question
Evaluate local information sharing for grid exploration.

## Experimental design
Five agents explore a 20 by 20 grid for 100 steps. Agents exchange visited cells within Manhattan distance two. Compare random walks with preference for locally unvisited neighbors across 20 seeds.

## Reproduction
Run `python experiment.py` and `python -m unittest discover -v`. GitHub Actions stores the generated JSON as a benchmark artifact.

## Limitations
Sequential updates, no physical dynamics, collision constraints, obstacles or communication bandwidth model. Coverage is a simulation metric only.

## Interpretation
Report both baseline and proposed method, including unfavorable outcomes. Do not generalize synthetic results to real-world performance. This is an AI-assisted exploratory prototype, not a peer-reviewed study.
