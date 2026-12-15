import streamlit as st
import joblib

model = joblib.load("Myai.pkl")

st.set_page_config(page_title="Home Price Prediction", layout="wide")

st.sidebar.image(
    "https://cdn.pixabay.com/photo/2015/12/28/02/58/home-1110868_1280.png",
    width=150
)

st.sidebar.title("Home")

option = st.sidebar.selectbox("Option", ["Overview", "Prediction"])


data = {
    "Indore": 1,
    "Ujjain": 2,
    "Dewas": 0
}


if option == "Overview":

    st.title("🏠 Home Price Prediction")
    st.subheader("Welcome!")
    
    st.write("Predict your house price easily using Machine Learning.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Find Your Dream Home")
        st.write("Enter your house details and get an estimated price.")
        st.write("📍 Available Locations: Indore, Rajasthan, London")
        st.write("📊 Model: Linear Regression")
        st.write("⚡ Fast and Easy Prediction")

    with col2:
        st.image(
            "https://images.unsplash.com/photo-1600585154340-be6161a56a0c",
            width=450
        )

    st.divider()

    st.subheader("Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("🏠 Easy Prediction")

    with col2:
        st.write("📊 Machine Learning")

    with col3:
        st.write("💰 Price Estimation")


elif option == "Prediction":

    st.title("Home Price Prediction")
    st.write("Enter your house details below:")

    col1, col2 = st.columns(2)

    with col1:
        d = st.text_input("Area (sqft):")

    with col2:
        c = st.text_input("Bedrooms:")

    col1, col2 = st.columns(2)

    with col1:
        a = st.selectbox(
            "Location:",
            ["Indore", "Ujjain", "Dewas"]
        )

    with col2:
        e = st.text_input("House Age (Years):")

    if st.button("Predict Price"):

     if d and c and e:

        d = int(d)
        c = int(c)
        e = int(e)

        res = model.predict([[d, data[a], c, e]])

        price = res[0] * 100000

        st.metric(
    "Predicted House Price",
    f"₹ {price:,.0f}"
)

    else:
        st.warning("Please fill all the fields.")