# ODI Cricket Win Predictor

A machine learning project that predicts the winning probability of a batting team during the second innings of an ODI cricket match.

The application takes the current match situation as input and estimates the win probability of both teams using a trained Logistic Regression model.

## Features

- Predicts batting and bowling team win probabilities.
- Takes batting team, bowling team, venue, and match year as inputs.
- Considers target score, current score, wickets lost, and overs completed.
- Calculates runs required, balls remaining, Current Run Rate (CRR), and Required Run Rate (RRR).
- Handles invalid match situations and edge cases.
- Interactive web interface built with Streamlit.

## Tech Stack

- Python
- Pandas & NumPy
- Scikit-learn
- Matplotlib
- XGBoost
- Joblib
- Streamlit
- Jupyter Notebook

## Machine Learning

The project explores two classification models:

1. Logistic Regression
2. XGBoost Classifier

The final application uses Logistic Regression with a Scikit-learn Pipeline.

### Preprocessing

- StandardScaler for numerical features.
- OneHotEncoder for categorical features.
- ColumnTransformer to combine preprocessing steps.
- Logistic Regression for win probability prediction.

### Features Used

| Feature | Description |
|---|---|
| city | Match venue |
| batting_team | Team chasing the target |
| bowling_team | Team defending the target |
| total_score | Target score |
| run_left | Runs remaining |
| ball_left | Legal balls remaining |
| wkt_left | Wickets remaining |
| RRR | Required Run Rate |
| CRR | Current Run Rate |
| year | Match year |

## Project Structure

```text
winstat/
│
├── app.py
├── winstat.ipynb
├── odi_win_predictor.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

The raw CSV dataset is kept locally and is not included in the repository.

## Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
cd ODI-Cricket-Win-Predictor
```

Install dependencies:

```bash
pip install streamlit pandas numpy scikit-learn joblib matplotlib xgboost jupyter
```

## Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Model Usage

Select the batting team, bowling team, venue, and match year. Enter the target score and current match situation, then click **Predict Win Probability**.

The application displays the estimated winning probability of both teams.

## Dataset

The original ODI ball-by-ball dataset is not included in this repository. It is used in the Jupyter Notebook for data processing, feature engineering, exploratory analysis, and model training.

## Future Improvements

- Improve prediction performance with additional match features.
- Add more venues and teams.
- Deploy the application online.
- Explore additional machine learning models.

---

**Built with Python and Machine Learning.**
