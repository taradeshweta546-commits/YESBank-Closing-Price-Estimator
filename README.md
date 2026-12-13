# YES Bank Stock Price Prediction Using Machine Learning

## Project Overview
This project uses Machine Learning algorithms to estimate the closing price of YES Bank shares based on historical stock market data.

The project implements Linear Regression and Random Forest Regression models and compares their performance.

## Dataset
- Dataset: YES Bank Stock Prices
- Features: Open, High, Low
- Target: Close
- Data frequency: Monthly
- Period: July 2005 – November 2020		

## Technologies Used
- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models
1. Linear Regression
2. Random Forest Regression

## Project Workflow
1. Data loading
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature selection
5. Model training
6. Model evaluation
7. Model comparison
8. Streamlit application development

## Project Files
- `app.py` – Streamlit application
- `random_forest.pkl` – Trained Random Forest model
- `linear_regression.pkl` – Trained Linear Regression model
- `requirements.txt` – Required Python libraries

## How to Run the Project

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## Important Note
This project is an educational demonstration. It estimates the closing price using Open, High, and Low values from the same monthly record. It does not guarantee future stock prices and should not be used as financial advice.

## Author
AIML Student

## License
This project is intended for educational purposes.
