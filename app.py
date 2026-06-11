import pickle
import streamlit as st
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

# 🎯 Load model
model_path = r"C:\Users\kkt\Videos\ml model\open\linear_regression_model.sav"
with open(model_path, "rb") as file:
    model = pickle.load(file)

# 🏷️ Streamlit UI
st.title("💪 Height → Weight Prediction App (Pydantic Validated)")
st.header("📏 Enter Height to Predict Weight")
st.markdown("**Made with ❤️ using Streamlit + Pydantic**")

# 🎯 Define Pydantic model for validation
class InputData(BaseModel):
    Height: float = Field(..., gt=0, lt=300, description="Height in cm")
    # num: int = Field(..., ge=0, le=100, description="Practice number")
    # pclass: int = Field(..., ge=1, le=3, description="Passenger class")

# 📥 Take inputs
height = st.number_input("Enter Height (cm)", min_value=0.0, max_value=300.0, value=150.0)
# num = st.number_input("Enter Practice Number", min_value=0, max_value=100, value=1)
# pclass = st.selectbox("Select Class", [1, 2, 3])

# 🔍 Validate and Predict
if st.button("Predict Weight ⚡"):
    try:
        # Validation
        data = InputData(Height=height)
        input_df = pd.DataFrame([data.dict()])
        
        # Prediction
        prediction = model.predict(input_df)
        st.success(f"✅ Predicted Weight: **{prediction[0]:.2f} kg**")
        st.balloons()

    except ValidationError as e:
        st.error("⚠️ Input Validation Failed:")
        st.json(e.errors())
