import pickle
import streamlit as st
import pandas as pd
model = r"C:\Users\kkt\Videos\ml model\open\linear_regression_model.sav"
with open(model, "rb") as file:
    model = pickle.load(file)
    
# 🏷️ App title and intro
st.title("height and Weight preidiction")
st.header("EENter your details")
st.markdown("Ok dong this ")


height = st.number_input("Height dalo in (cm)", min_value=0.0, max_value=300.0, value=150.0 )
# num = st.number_input("mann lo practice hai bri")
# pclass = st.selectbox("pclass (selected itens)", [1,2,34])


input_data = pd.DataFrame({
    "Height" : [height]
#     "num": [num],
#     "pclass":[pclass]
})

if st.button("predict weight"):
    pred = model.predict(input_data)
    st.success(f"prediction sucesfully : {pred[0]:.2f} kg")
    st.balloons()

    
    
    