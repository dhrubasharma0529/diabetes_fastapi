import requests
import streamlit as st
url = "https://bb6dcd279c98.ngrok-free.app/predict"
feature_columns =['Age','Pregnancies', 'BMI', 'Glucose', 'BloodPressure', 'HbA1c', 'LDL',
       'HDL', 'Triglycerides', 'WaistCircumference', 'HipCircumference', 'WHR',
       'FamilyHistory', 'DietType', 'Hypertension', 'MedicationUse']
print(url)
st.write("This web will detect the diabetes from the given sample input value")
list1 = []
for i in feature_columns:
    z=st.number_input(f"Enter the value for {i}")
    list1.append(z)
dict1 = {"input_data":list1}
submit = st.button("Enter the Submit button.")
if submit:
    try:
        response = requests.post(url,json=dict1)
        st.write(response)
        if response.status_code == 200:
            result = response.json()
            st.write(result)
        else:
            st.write("Error handling.")
    except Exception as e:
        st.write(e)