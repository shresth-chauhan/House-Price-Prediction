import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.title("House Price Predictor")

overall_qual = st.number_input("Overall Quality")
gr_liv_area = st.number_input("Living Area (sq ft)")
garage_cars = st.number_input("Garage Cars")
garage_area = st.number_input("Garage Area")
total_bsmt_sf = st.number_input("Basement Area")

if st.button("Predict"):
    result = model.predict(
        [[overall_qual,
          gr_liv_area,
          garage_cars,
          garage_area,
          total_bsmt_sf]]
    )

    st.success(f"Predicted Price: ${result[0]:,.2f}")