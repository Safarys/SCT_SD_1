import streamlit as st

def add_bg_from_url():
    st.markdown(
        """
        <style>
        
        .stApp {
            background-image: url("http://wallpapercave.com/wp/zwCETTo.jpg");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }

        
        h1 {
            color: #ffffff;
            text-align: center;
        }

        
        label, .stNumberInput label, .stSelectbox label {
            color: #ffffff !important;
            font-weight: bold;
        }

        
        .stSuccess {
            background-color: rgba(255, 255, 255, 0.8);
            color: #000000;
            font-weight: bold;
            padding: 10px;
            border-radius: 10px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg_from_url()


def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

st.title("🌡️ Temperature Converter")
st.write("Convert temperatures between **Celsius**, **Fahrenheit**, and **Kelvin**.")

col1, col2 = st.columns(2)

with col1:
    from_unit = st.selectbox("From Unit", ["Celsius", "Fahrenheit", "Kelvin"])
with col2:
    to_unit = st.selectbox("To Unit", ["Celsius", "Fahrenheit", "Kelvin"])

value = st.number_input("Enter the temperature value:", format="%.2f")

if st.button("Convert"):
    if from_unit == to_unit:
        st.warning("⚠️ Please select two different units!")
    else:
        if from_unit == "Celsius" and to_unit == "Fahrenheit":
            result = celsius_to_fahrenheit(value)
        elif from_unit == "Fahrenheit" and to_unit == "Celsius":
            result = fahrenheit_to_celsius(value)
        elif from_unit == "Celsius" and to_unit == "Kelvin":
            result = celsius_to_kelvin(value)
        elif from_unit == "Kelvin" and to_unit == "Celsius":
            result = kelvin_to_celsius(value)
        elif from_unit == "Fahrenheit" and to_unit == "Kelvin":
            result = fahrenheit_to_kelvin(value)
        elif from_unit == "Kelvin" and to_unit == "Fahrenheit":
            result = kelvin_to_fahrenheit(value)
        else:
            result = None

        if result is not None:
            st.success(f"Converted Value: **{result:.2f} {to_unit}**")

st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}     
    footer {visibility: hidden;}        
    header {visibility: hidden;}        
    </style>
    """,
    unsafe_allow_html=True
)