# Fraud Detection in Digital Payments (UPI / Cards)

A machine learning based fraud detection system developed to identify suspicious digital payment transactions using classification techniques.

## Problem Statement
Digital transactions such as UPI, debit cards, and credit cards are vulnerable to fraud. This project detects fraudulent behavior automatically.

## Algorithms Used
- Random Forest Classifier (Supervised Classification)

Isolation Forest was originally listed here but was fitted and discarded, so it has been removed (see `docs/DECISIONS.md`).

## Features
- Detects suspicious payment records
- Fraud vs Legit visualization
- Precision, Recall, F1-score and confusion-matrix evaluation of the Random Forest on a stratified 80/20 hold-out split (printed by `fraud_detection.py`)
- Combined fraud decision logic in `app.py`: a Random Forest vote plus two threshold rules (`amount > 180`, `time > 45`); 2 or more votes = fraud

## Libraries
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Dataset
Custom transaction dataset with legitimate and fraudulent transactions.

## Model evaluation (current dataset)
`python fraud_detection.py` prints the metrics below (scikit-learn 1.9.1, `random_state=42`).
The test set is only 12 rows (2 frauds), so treat these numbers as indicative, not reliable:

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Legitimate | 0.83 | 1.00 | 0.91 | 10 |
| Fraud | 0.00 | 0.00 | 0.00 | 2 |

Accuracy is 0.83 but the Random Forest alone caught **0 of 2** held-out frauds.

## Run
python fraud_detection.py
