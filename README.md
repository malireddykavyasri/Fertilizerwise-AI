# FertilizerWise AI

## Dataset (read this first)
`dataset/fertilizer.csv` is SYNTHETIC: 4000 random rows labelled by the rules in `make_dataset.py`.
Scores show how well the model relearns those rules, NOT real farm accuracy. Crop does not affect the labels.
Say this in your report and viva. Replace with real labelled data (same columns) and retrain for real use.

## Run (Windows PowerShell, Python 3.11 or newer)
    cd FertilizerWise_AI
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python train_model.py
    streamlit run app.py
If activation is blocked: `Set-ExecutionPolicy -Scope Process RemoteSigned`

## Files
| File | What it does |
|---|---|
| app.py | Home page and sidebar navigation |
| make_dataset.py | Recreates the dataset |
| train_model.py | Trains, compares and saves models |
| database.py | Saves and reads history (SQLite) |
| utils/preprocessing.py | Crops, input limits, validation, encoding |
| utils/recommendation.py | Prediction and fertilizer facts |
| utils/visualization.py | Chart and nutrient cards |
| pages/ | One file per screen |
| models/ | Saved model, preprocessor, metrics, confusion matrix |
| assets/ | Logo and banner |
| .streamlit/config.toml | Colour theme |

## GitHub
Create an empty repository on github.com, then:

    git init
    git add .
    git commit -m "FertilizerWise AI"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/FertilizerWise_AI.git
    git push -u origin main

## Streamlit Community Cloud
1. Sign in at share.streamlit.io with GitHub.
2. Create app, pick the repository, branch `main`, file `app.py`.
3. In Advanced settings choose your local Python version, then Deploy.
4. Copy the public `.streamlit.app` URL into your report.

Note: cloud storage is temporary, so history can reset, and all visitors share one history.
For permanent per-user history use a hosted database and login.
