# 🌍 Life Expectancy Prediction — Machine Learning Project

Predicting life expectancy using socio-economic and health indicators with **Linear Regression, Ridge, Lasso, and ElasticNet**.  
This end-to-end ML project includes:

- 🔍 Data Cleaning  
- 📊 EDA  
- 🧮 Feature Engineering  
- 🧪 Model Training & Tuning  
- 🧠 Regularization (Ridge, Lasso, ElasticNet)  
- 🌐 Flask Web App  
- 🎨 Clean Minimal UI  
- 📁 Deployment Ready GitHub Repo  

---

## 📈 Project Overview

Life expectancy is influenced by multiple factors such as mortality rates, disease prevalence, income, schooling, immunization coverage, and more.  
This project builds a regression-based ML model to estimate **Life Expectancy (in years)** for a country in a given year.

### 🎯 Goal  
Build a clean, interpretable machine learning model and deploy it using a Flask web interface.

---

## 🧠 Tech Stack

| Category | Tools |
|---------|-------|
| Language | Python |
| ML Libraries | Pandas, NumPy, Scikit-Learn |
| Visualization | Matplotlib, Seaborn |
| Deployment | Flask |
| UI | HTML, Bootstrap |
| Model Saving | Joblib |

---

## 📂 Project Structure

Life_Expectancy_Project/
│── app/
│ ├── app.py
│ └── templates/
│ └── index.html
│
│── models/
│ ├── elastic_life.pkl
│ ├── scaler.pkl
│ └── feature_names.pkl
│
│── notebooks/
│ └── EDA.ipynb
│
│── data/
│ └── life_expectancy.csv (optional)
│
│── requirements.txt
│── README.md
│── .gitignore


---

## 📘 Dataset Description

Source: **World Health Organization (WHO) — GHO Life Expectancy Dataset**

Contains **22 features** including:

- Life expectancy  
- Adult mortality  
- Alcohol consumption  
- BMI  
- Immunization coverage (Polio, Diphtheria, Hepatitis B)  
- Disease prevalence (HIV/AIDS)  
- GDP  
- Schooling  
- Population  
- Status (Developing/Developed)

After cleaning → final selected features used for modeling.

---

## 🧹 Data Preprocessing

✔ Removed duplicates  
✔ Cleaned column names  
✔ Filled missing numeric values with **median**  
✔ Filled missing categorical values with **mode**  
✔ Dropped redundant and highly correlated columns  
✔ One-Hot Encoding for `Status`  
✔ Standardized numeric features using `StandardScaler`  

---

## 📊 Exploratory Data Analysis Highlights

### 🔗 Correlation Insights

| Feature | Correlation with Life Expectancy |
|---------|----------------------------------|
| Schooling | +0.71 |
| Income Composition | +0.69 |
| BMI | +0.55 |
| Adult Mortality | **–0.69** |
| HIV/AIDS | –0.55 |
| Thinness (1–19 yrs) | –0.46 |

### 📈 Visualizations  
- Distribution of life expectancy  
- Correlation heatmap  
- Scatter plots of key features  
- Boxplots comparing Developed vs Developing nations  

---

## 🤖 Model Training & Results

Multiple models were trained:

| Model | R² Score | MAE |
|-------|---------|------|
| Linear Regression | 0.8136 | 2.91 |
| Ridge Regression | 0.8133 | 2.92 |
| Lasso Regression | 0.8135 | 2.92 |
| **ElasticNet** | **0.8136** | **2.92** |

### 🏆 Final Model: **ElasticNet**  
Best balance of bias-variance & regularization stability.

---

## 💾 Deployment (Flask Web App)

A clean UI built using Bootstrap where users input:

- Mortality, BMI, GDP  
- Immunization rates  
- Alcohol, thinness  
- Income composition, schooling  
- Development status  

And instantly receive:

### 🎉 Predicted Life Expectancy (displayed at top)

---

## 🎨 UI Preview

*(Insert your own screenshot)*

---

## 🚀 How to Run This Project Locally

```bash
# Clone repository
git clone https://github.com/<your-username>/life-expectancy-prediction.git
cd life-expectancy-prediction

# Create virtual environment
python -m venv venv
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
cd app
python app.py
