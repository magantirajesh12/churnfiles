# churnfiles
# ChurnXAI: Customer Churn Prediction with Explainable AI

ChurnXAI predicts whether a telecom customer is likely to leave and shows which factors influenced each prediction.

**Live demo:** PASTE-YOUR-RENDER-LINK-HERE (password protected; the free plan may take about a minute to wake up)

## Features

- Single-customer churn prediction with a risk band
- Explanation of each prediction using XGBoost native TreeSHAP
- Batch scoring for customer lists
- Model performance and churn breakdown dashboard
- Global feature importance for a ChurnNet-inspired deep learning model

## Model Performance

XGBoost (depth 2), evaluated on 1,409 held-out customers.

| Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---:|---:|---:|---:|---:|
| 80.13% | 62.30% | 63.64% | 62.96% | 85.85% |

## Dataset

IBM Telco Customer Churn (7,043 records). The dataset is not included in this repository.

## Tech Stack

Python, Flask, Gunicorn, XGBoost, scikit-learn, pandas, HTML, CSS, JavaScript, Docker, Render

## Project Structure

```text
churnxai-render-files/
├── ml_backend/        Flask API and saved model files
├── public/            Dashboard
├── Dockerfile
├── render.yaml
└── requirements-deploy.txt
```

## Run Locally (Python 3.12)

```bash
cd churnxai-render-files
pip install -r requirements-deploy.txt
cd ml_backend
python -m flask --app wsgi run --port 8000
```

Open http://localhost:8000

## Limitations

- SHAP values describe model behaviour, not the causes of churn.
- The in-app login is for demonstration only.
- Individual customer explanations for the deep learning model are not included.

## Authors

- M. Rajesh (24NG5A6105)
- CH. Yashwanthi Naga Sai (23NG1A6114)
- M. Yasaswi (23NG1A6136)
- K. Harshitha (23NG1A6128)

B.Tech, Artificial Intelligence and Machine Learning
