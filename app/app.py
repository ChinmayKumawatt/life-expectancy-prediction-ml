from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load model + scaler + feature names
model = joblib.load("../models/elastic_life.pkl")
scaler = joblib.load("../models/scaler.pkl")
feature_names = joblib.load("../models/feature_names.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    
    if request.method == "POST":
        
        # Collect numeric inputs
        year = float(request.form["Year"])
        adult_mortality = float(request.form["Adult_Mortality"])
        alcohol = float(request.form["Alcohol"])
        percentage_expenditure = float(request.form["percentage_expenditure"])
        BMI = float(request.form["BMI"])
        polio = float(request.form["Polio"])
        diphtheria = float(request.form["Diphtheria"])
        HIV = float(request.form["HIV/AIDS"])
        GDP = float(request.form["GDP"])
        population = float(request.form["Population"])
        thinness_1 = float(request.form["thinness_1_19"])
        income_comp = float(request.form["Income_comp"])
        schooling = float(request.form["Schooling"])
        
        status = request.form["Status"]   # categorical
        
        # Build dataframe
        input_dict = {
            "Year": [year],
            "Adult_Mortality": [adult_mortality],
            "Alcohol": [alcohol],
            "percentage_expenditure": [percentage_expenditure],
            "BMI": [BMI],
            "Polio": [polio],
            "Diphtheria": [diphtheria],
            "HIV/AIDS": [HIV],
            "GDP": [GDP],
            "Population": [population],
            "thinness_1-19_years": [thinness_1],
            "Income_composition_of_resources": [income_comp],
            "Schooling": [schooling],
            "Status_Developing": [1 if status == "Developing" else 0]
        }
        
        df = pd.DataFrame(input_dict)
        
        # Add missing columns (if any)
        for col in feature_names:
            if col not in df:
                df[col] = 0
        
        df = df[feature_names]
        
        # Scale
        df_scaled = scaler.transform(df)
        
        # Predict
        prediction = model.predict(df_scaled)[0]
        prediction = round(prediction, 2)
    
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
