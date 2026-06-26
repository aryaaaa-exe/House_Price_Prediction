import streamlit as st
import base64
import joblib

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="HomeValue",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------
# LOAD CSS
# ---------------------------------------------------

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style.css")
model = joblib.load("Best_House_Price_Model.pkl")
# ---------------------------------------------------
# HIDE STREAMLIT DEFAULT UI
# ---------------------------------------------------

st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

.block-container{

padding:0rem;

}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# LOAD IMAGE
# ---------------------------------------------------

def get_base64(path):
    with open(path, "rb") as img:
        return base64.b64encode(img.read()).decode()

hero = get_base64("hero.jpg")

# ---------------------------------------------------
# NAVBAR
# ---------------------------------------------------

st.markdown("""

<div class="navbar">

<div class="logo">
🏡 HomeValue
</div>

<div class="nav-links">

<a href="#">Home</a>
<a href="#">Properties</a>
<a href="#">Predict</a>
<a href="#">About</a>

</div>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# HERO
# ---------------------------------------------------

st.markdown(f"""

<div class="hero"
style="background-image:url(data:image/jpg;base64,{hero});">

<div class="hero-content">


</div>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# ABOUT
# ---------------------------------------------------

st.markdown("""

<div class="section">

<div class="about">

<img src="https://images.unsplash.com/photo-1568605114967-8130f3a36994">

<div class="about-text">

<h2>

Great Locations.
Stronger Futures.

</h2>

<p>

Our AI-powered prediction model analyzes multiple
property features including location, living area,
condition, grade, and amenities to estimate market
value with high accuracy.

Whether you're buying, selling or simply exploring,
our estimator helps you make informed decisions.

</p>

</div>

</div>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# FEATURED PROPERTIES
# ---------------------------------------------------

st.markdown("""

<div class="section">

<h2 class="section-title">

Featured Properties

</h2>

<div class="cards">

<div class="card">

<img src="https://images.unsplash.com/photo-1600585154340-be6161a56a0c">

<div class="card-content">

<h3>Luxury Villa</h3>

<p>4 Bed • 3 Bath • 6200 sqft</p>

<div class="price">$1,240,000</div>

</div>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1570129477492-45c003edd2be">

<div class="card-content">

<h3>Modern Residence</h3>

<p>3 Bed • 2 Bath • 4200 sqft</p>

<div class="price">$865,000</div>

</div>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1512917774080-9991f1c4c750">

<div class="card-content">

<h3>Elegant Mansion</h3>

<p>5 Bed • 5 Bath • 8400 sqft</p>

<div class="price">$2,150,000</div>

</div>

</div>

</div>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# PREDICTION SECTION
# ---------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
"""
<h1 style="
text-align:center;
color:#1E6F5C;
margin-bottom:40px;
">
Estimate Your Property Value
</h1>
""",
unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    bedrooms = st.number_input(
        "🛏 Bedrooms",
        min_value=0,
        max_value=10,
        value=3
    )

    bathrooms = st.number_input(
        "🛁 Bathrooms",
        min_value=0.0,
        max_value=10.0,
        value=2.0
    )

    sqft_living = st.number_input(
        "🏠 Living Area (sqft)",
        min_value=500,
        max_value=15000,
        value=1800
    )

    floors = st.number_input(
        "🏢 Floors",
        min_value=1,
        max_value=5,
        value=2
    )

    waterfront = st.selectbox(
        "🌊 Waterfront",
        ["No","Yes"]
    )

    view = st.slider(
        "🌄 View Rating",
        0,
        4,
        2
    )

with col2:

    condition = st.slider(
        "🏡 Condition",
        1,
        5,
        3
    )

    grade = st.slider(
        "⭐ Grade",
        1,
        13,
        7
    )

    sqft_above = st.number_input(
        "⬆ Above Ground Area",
        value=1500
    )

    sqft_basement = st.number_input(
        "⬇ Basement Area",
        value=300
    )

    lat = st.number_input(
        "📍 Latitude",
        value=47.55,
        format="%.5f"
    )

    sqft_living15 = st.number_input(
        "🏘 Nearby Avg Living Area",
        value=1800
    )

waterfront = 1 if waterfront == "Yes" else 0

import pandas as pd
import joblib

model = joblib.load("Best_House_Price_Model.pkl")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("💰 Estimate Price"):

    input_data = pd.DataFrame({

        "bedrooms":[bedrooms],
        "bathrooms":[bathrooms],
        "sqft_living":[sqft_living],
        "floors":[floors],
        "waterfront":[waterfront],
        "view":[view],
        "condition":[condition],
        "grade":[grade],
        "sqft_above":[sqft_above],
        "sqft_basement":[sqft_basement],
        "lat":[lat],
        "sqft_living15":[sqft_living15]

    })

    prediction = model.predict(input_data)[0]

    st.markdown(f"""
    <div style="
        background:white;
        border-radius:25px;
        padding:35px;
        text-align:center;
        margin-top:30px;
        box-shadow:0px 10px 30px rgba(0,0,0,.1);
    ">

    <h3 style="color:#1E6F5C;">
    Estimated Market Value
    </h3>

    <h1 style="
    color:#155344;
    font-size:52px;
    ">

    ${prediction:,.0f}

    </h1>

    <p style="color:gray;">
    Generated using the Gradient Boosting Regression Model
    </p>

    </div>

    """, unsafe_allow_html=True)

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("""

<div class="footer">

<h2>

HomeValue

</h2>

<p>

Built using Python • Streamlit • Scikit-Learn

</p>

</div>

""", unsafe_allow_html=True)