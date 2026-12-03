
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model_hydrowallai.pkl")

features = [
    "bed_temp_mtz1_C",
    "bed_temp_mtz2_C",
    "bed_temp_mtz3_C",
    "wall_temp_mtz1_C",
    "wall_temp_mtz2_C",
    "wall_temp_mtz3_C",
    "air_temp_inlet_C",
    "ambient_temp_1_C",
    "pressure_inlet_Pa",
    "relative_humidity_inlet_pct",
    "air_velocity_inlet_m_s"
]

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            values = [float(request.form[f]) for f in features]
            input_data = pd.DataFrame([values], columns=features)
            prediction = round(float(model.predict(input_data)[0]), 2)
        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
