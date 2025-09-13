import numpy as np
import joblib
MODEL_PATH= "C:\\Users\\Acer-nitro5\\Desktop\\Logistic_regression\\logistic_regression_model.joblib"
SCALER_PATH= "C:\\Users\\Acer-nitro5\\Desktop\\Logistic_regression\\diabetes_scaler.joblib"
def predict_diabetes (input_data:list,model=MODEL_PATH,scaler=SCALER_PATH):
    model = joblib.load(model)
    scaler = joblib.load(scaler)

    input_to_numpy = np.array([input_data])
    scaled_data = scaler.transform(input_to_numpy)
    prediction = model.predict(scaled_data)
    loaded_map = {0:"You have no diabetes",1:"you have diabetes"}
    return loaded_map[prediction[0]]

if __name__ == "__main__":
    sample=[ 
    45,    # Age
    3,     # Pregnancies
    29.5,  # BMI
    150,   # Glucose
    85,    # BloodPressure
    5.8,   # HbA1c
    120,   # LDL
    45,    # HDL
    160,   # Triglycerides
    92,    # WaistCircumference
    102,   # HipCircumference
    0.90,  # WHR
    1,     # FamilyHistory
    0,     
    1,     
    0      
]
    result = predict_diabetes(sample)
    print(result)
    