# Support Ticket Routing & Review

[Live demo](https://sangeeth-ai-engineering-labs.onrender.com/ticket-routing)

A FastAPI service that classifies synthetic support tickets with TF-IDF and logistic regression. Low-confidence predictions receive a review flag. The evaluation reports precision, recall, errors, and review volume at several thresholds.

- `backend.py` defines the labeled data, classifier, prediction API, and evaluation.
- `frontend.py` defines the interactive demo page and uses the form in `page.py`.
- `test_backend.py` checks classification, uncertainty handling, and review workload.

## Run locally

Use Python 3.11 or newer. From this repository:

```sh
python -m pip install -r requirements.txt
python -m unittest
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000. The linked live demo uses the shared portfolio deployment.

**Exercise:** Compare the review workload and accuracy among automatically accepted predictions at thresholds of 0.50, 0.65, and 0.80. Choose a threshold that fits a target accuracy and state how many tickets still need review.

**Stretch:** Add ambiguous held-out tickets and compare calibrated and uncalibrated scores using a separate calibration set.

The demo returns review flags for individual requests. It uses synthetic data and has no persistent queue.
