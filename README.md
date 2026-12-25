# Why drug discovery AI needs fair benchmarks

**Research entry 11 · Illustrative computational exercise on synthetic data**

## Source

Wu et al. (2018). MoleculeNet: a benchmark for molecular machine learning. *Chemical Science*. https://doi.org/10.1039/C7SC02664A

## Research motivation

A machine-learning model can look excellent on a dataset and still fail on a new molecule. In molecular research, comparing models is especially difficult when every group uses different datasets, descriptors and evaluation rules. MoleculeNet was designed to improve that situation.

## Methods and evidence

The authors assembled existing molecular datasets, defined evaluation metrics and compared computational approaches across tasks. The resource covers different kinds of molecular-property prediction, providing a common framework for discussing model strengths and weaknesses.

## Finding

The benchmark found that learned molecular representations could be highly useful, but it also emphasized limitations such as sparse data and imbalanced labels. Model architecture alone does not determine whether a prediction task is solved.

## Critical appraisal

Random data splits may overestimate generalization when similar chemical structures occur in training and test sets. A fair benchmark requires matching datasets, splits, labels and metrics. A prediction of a molecular property is not evidence of therapeutic effectiveness.

## Computational or methodological companion

Compute ROC AUC and average precision on an invented classification ranking; it demonstrates benchmark metrics, not a MoleculeNet reproduction.

**Evidence classification:** Fictional teaching data — not original paper measurements.

![Generated analysis chart](chart.png)

### Reproduce the companion

From this folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
```

Files: `data.json` (inputs and provenance), `analysis.py` (runnable demonstration), `analysis.ipynb` (editable notebook), `results.csv` and `chart.png` (generated outputs). The Python script was executed; the notebook is supplied as equivalent source. This is not a full paper reproduction. No experimental results, model improvements, clinical predictions or patient-level findings are claimed.

## Next research question

This is the paper I would use as a foundation for learning virtual screening. I want to understand the evaluation system before chasing impressive accuracy scores, because a modest but reliable baseline is more informative than an unrepeatable result.

## Publication links

Add the URL of your matching Medium article after publication. Keep this as a paper-review and educational-analysis entry rather than presenting it as original scientific research.

