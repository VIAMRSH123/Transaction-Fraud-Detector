# Decisions

## IsolationForest removed (2026-12-02, backlog A4)

`fraud_detection.py` fitted an `IsolationForest` and never used it: it was not scored, not saved to a
pickle, and `app.py` never loaded it. The README nevertheless listed it as an algorithm.

Decision: remove it rather than wire it in. Using its anomaly score in `app.py` would change fraud
decisions and require shipping a new pickle, and with 60 rows (8 frauds) there is no held-out data to
show it helps. The Random Forest is seeded independently, so removing the dead code does not change
the trained model or the printed metrics. If an unsupervised score is wanted later, add it as its own
backlog item with an evaluation.
