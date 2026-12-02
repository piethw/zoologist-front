import requests
import streamlit as st

"""
# Zoologist front
"""

st.markdown(
    """
Enter the characteristics of a penguin and get a prediction of its species.
"""
)

# 1. Controls: one input per feature the model needs
island = st.selectbox("Island", ["Biscoe", "Dream", "Torgersen"])
bill_length_mm = st.number_input("Bill length (mm)", min_value=0.0, value=44.0, step=0.1)
bill_depth_mm = st.number_input("Bill depth (mm)", min_value=0.0, value=17.0, step=0.1)
flipper_length_mm = st.number_input("Flipper length (mm)", min_value=0.0, value=200.0, step=1.0)
body_mass_g = st.number_input("Body mass (g)", min_value=0.0, value=4200.0, step=50.0)
sex = st.radio("Sex", ["Male", "Female"])

# 2. The API's address, kept in one variable, to switch to the cloud version later
API_URL = "http://127.0.0.1:8000/predict"


# 3. The dictionary to hold the parameters sent to the API
params = {  # CHECK: keys must match your API's parameter names exactly
    "island": island,
    "bill_length_mm": bill_length_mm,
    "bill_depth_mm": bill_depth_mm,
    "flipper_length_mm": flipper_length_mm,
    "body_mass_g": body_mass_g,
    "sex": sex,
}

# 4. Call the API only when the user clicks
if st.button("Predict species"):
    try:
        response = requests.get(API_URL, params=params, timeout=10)
    except requests.exceptions.ConnectionError:
        st.error("Cannot reach the API. Is it running?")
    else:
        if response.status_code == 200:
            result = response.json()
            # 5. Display the result. Start with the full JSON to see its structure,
            # then pick out the key that holds the prediction.
            st.success(f"Predicted species: **{result['species']}**")
            st.write(f"Probability: {result['probability']:.0%}")
        else:
            st.error(f"The API returned an error (status {response.status_code})")
            st.write(response.text)
