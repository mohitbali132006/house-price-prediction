# House Price Prediction API & Streamlit UI

An end-to-end machine learning web application for predicting house prices using a REST API backend (`app.py`), a Streamlit frontend (`frontend.py`), and a trained ML pipeline.

## Project Structure

```text
house-price-prediction/
├── model/
│   ├── main.py          # Model training script (generates model.pkl)
│   ├── predict.py       # Prediction logic
│   └── pipeline.pkl     # Saved preprocessing pipeline
├── schema/
│   └── user_input.py    # Pydantic input validation schema
├── app.py               # FastAPI backend server
├── frontend.py          # Streamlit user interface
├── requirnment.txt      # Python dependencies
└── .gitignore           # Excludes large model files and cache


```

## How to Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirnment.txt
   ```
2. **Generate the model file** (`model/model.pkl` is excluded from Git due to GitHub's 100 MB limit):
   ```bash
   python model/main.py
   ```
3. **Start the FastAPI backend** (Terminal 1):
   ```bash
   uvicorn app:app --reload
   ```
4. **Start the Streamlit UI** (Terminal 2):
   ```bash
   streamlit run frontend.py
   ```
