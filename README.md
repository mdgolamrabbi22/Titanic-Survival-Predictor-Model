# 🚢 Titanic Survival Predictor

A machine learning project that predicts whether a Titanic passenger would have survived, based on details like class, sex, age, fare, and port of embarkation. The model is a Random Forest Classifier, and the interface is built with Streamlit.

![App Screenshot](screenshot.png)

## Features

- Data cleaning (missing value handling, categorical encoding)
- Random Forest Classifier trained on the Titanic dataset
- Interactive Streamlit web app with survival probability

## Tech Stack

Python | Pandas | NumPy | Scikit-learn | Seaborn | Streamlit | Joblib

## Model Details

| Item | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| `n_estimators` | 100 |
| `max_depth` | 5 |
| Test size | 20% |
| Accuracy | ~81.56% |

**Features used:** `pclass`, `sex`, `age`, `sibsp`, `parch`, `fare`, `embarked`
**Target:** `survived`

**Preprocessing:**
- `age`: missing values filled with the median
- `embarked`: missing values filled with the mode
- `sex`: female = 0, male = 1
- `embarked`: C = 0, Q = 1, S = 2

## Project Structure

```
Titanic Model Training/
├── Model_Train.ipynb     # Data cleaning and model training
├── app.py                # Streamlit web app
├── titanic_model.pkl     # Trained model
├── requirements.txt
└── README.md
```

## Run Locally

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app
   ```bash
   streamlit run app.py
   ```

4. Open `http://localhost:8501` in your browser.

## Example Predictions

| Input | Result |
|---|---|
| Female, 1st class, age 30, fare 80 | ~92% survival chance |
| Male, 1st class, age 39, fare 500 | ~53% survival chance |

## Future Improvements

- Feature engineering (family size, title extracted from name)
- Hyperparameter tuning with GridSearchCV
- Cross-validation for more reliable evaluation
- Deploy online with Streamlit Community Cloud

## Author

**Your Name**
[LinkedIn](https://www.linkedin.com/in/md-golam-rabbi-11a920330/) | [GitHub]([https://github.com/your-username](https://github.com/mdgolamrabbi22))
