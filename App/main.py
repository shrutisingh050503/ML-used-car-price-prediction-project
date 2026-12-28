
import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)

# ==========================================
# 2. LOAD MODEL AND ENCODING MAPPINGS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_DIR / "final_random_forest_model.joblib"
MAPPING_PATH = PROJECT_DIR / "encoding_maps.joblib"

@st.cache_resource
def load_model_and_mappings():

    model = joblib.load(MODEL_PATH)
    mappings = joblib.load(MAPPING_PATH)

    return model, mappings


try:
    model, mappings = load_model_and_mappings()
    model_loaded = True

except Exception as e:
    model_loaded = False
    st.error(f"Model loading failed: {e}")


# ==========================================
# 3. FREQUENCY ENCODING MAPPINGS
# ==========================================


# ==========================================
# 3. LOAD FREQUENCY ENCODING MAPPINGS
# ==========================================

if model_loaded:

    # Load owner mapping
    Owner_Mapping = mappings["Owner_Mapping"]

    # Load frequency mappings
    Brand_Freq = mappings["Brand_Freq"]
    Model_Freq = mappings["Model_Freq"]
    Version_Freq = mappings["Version_Freq"]

    # Load dependent dropdown mappings
    Brand_Model_Map = mappings["Brand_Model_Map"]

    Brand_Model_Version_Map = mappings[
        "Brand_Model_Version_Map"
    ]

    # Convert Series into dictionaries if required
    if isinstance(Brand_Freq, pd.Series):
        Brand_Freq = Brand_Freq.to_dict()

    if isinstance(Model_Freq, pd.Series):
        Model_Freq = Model_Freq.to_dict()

    if isinstance(Version_Freq, pd.Series):
        Version_Freq = Version_Freq.to_dict()

    st.success("All mappings loaded successfully!")

else:
    st.error("Model and mappings could not be loaded.")
    st.stop()

# ==========================================
# 4. PAGE TITLE
# ==========================================

st.title("🚗 Used Car Price Prediction")

st.write(
    "Enter the details of your car below to estimate its "
    "selling price using our Machine Learning model."
)

st.divider()


# ==========================================
# 5. USER INPUT SECTION
# ==========================================

if model_loaded:

    st.subheader("Car Information")

    # --------------------------------------
    # Numerical Features
    # --------------------------------------

    st.markdown("### 1. Numerical Features")

    col1, col2, col3 = st.columns(3)

    with col1:

        Km_Driven = st.number_input(
            "Kilometers Driven",
            min_value=1,
            max_value=2360457,
            value=65000,
            step=1000
        )

        Mileage = st.number_input(
            "Mileage (Kmpl)",
            min_value=0.0,
            max_value=45.18919,
            value=18.6,
            step=0.1
        )

        Engine = st.number_input(
            "Engine (CC)",
            min_value=624,
            max_value=3604,
            value=1197,
            step=10
        )

    with col2:

        Max_Power = st.number_input(
            "Maximum Power (bhp)",
            min_value=0.0,
            max_value=400.0,
            value=82.0,
            step=1.0
        )

        Torque = st.number_input(
            "Torque (Nm)",
            min_value=47.07192,
            max_value=3726.527,
            value=114.0,
            step=1.0
        )

        Seats = st.number_input(
        "Number of Seats",
        min_value=2,
        max_value=14,
        value=5,
        step=1
    )


    with col3:

        Year = st.number_input(
            "Manufacturing Year",
            min_value=1983,
            max_value=2020,
            value=2018,
            step=1
        )

        # Automatically calculate car age
        Car_age = 2020 - Year

        # Automatically calculate kilometers per year
        Km_Per_Year = (
            Km_Driven / Car_age if Car_age > 0 else 0
        )

        # Display Car Age like other input fields
        st.number_input(
            "Car Age (Years)",
            value=int(Car_age),
            disabled=True
        )

        # Display Km Per Year like other input fields
        st.number_input(
            "Kilometers Driven Per Year",
            value=float(Km_Per_Year),
            format="%.2f",
            disabled=True
        )

    st.divider()

    # --------------------------------------
    # Categorical Features
    # --------------------------------------

    st.markdown("### 2. Categorical Features")

    col4, col5, col6 = st.columns(3)

    with col4:

        Fuel = st.selectbox(
            "Fuel Type",
            options=["Diesel", "LPG", "Petrol","CNG"]
        )

        Seller_Type = st.selectbox(
            "Seller Type",
            options=[
                "Individual",
                "Trustmark Dealer",
                "Dealer"
            ]
        )

    with col5:

        Transmission = st.selectbox(
            "Transmission",
            options=["Manual", "Automatic"]
        )

        Owner = st.selectbox(
            "Number of Previous Owners",
            options=[
                "Test Drive Car",
                "First Owner",
                "Second Owner",
                "Third Owner",
                "Fourth & Above Owner"
            ]
        )

    # --------------------------------------
    # Brand, Model and Version Dropdowns
    # --------------------------------------

    with col6:

        # ==========================================
        # DEPENDENT BRAND, MODEL AND VERSION DROPDOWNS
        # ==========================================

        with col6:

            # --------------------------------------
            # 1. BRAND DROPDOWN
            # --------------------------------------

            Brand_Options = sorted(
                Brand_Freq.keys(),
                key=lambda x: str(x)
            )

            Brand = st.selectbox(
                "Car Brand",
                options=Brand_Options,
                key="brand_select"
            )

            # --------------------------------------
            # 2. MODEL DROPDOWN
            # --------------------------------------

            Model_Options = Brand_Model_Map.get(
                Brand, []
            )

            if Model_Options:

                Model = st.selectbox(
                    "Car Model",
                    options=Model_Options,
                    key="model_select"
                )

            else:

                st.warning("No models available for this brand.")
                Model = None

            # --------------------------------------
            # 3. VERSION DROPDOWN
            # --------------------------------------

            if Model is not None:

                Version_Options = (
                    Brand_Model_Version_Map.get(
                        (Brand, Model), []
                    )
                )

                if Version_Options:

                    Version = st.selectbox(
                        "Car Version",
                        options=Version_Options,
                        key="version_select"
                    )

                else:

                    st.warning("No versions available.")
                    Version = None

            else:

                Version = None

    st.divider()

    # ==========================================
    # 6. PREDICTION BUTTON
    # ==========================================

    if st.button(
        "🔍 Predict Used Car Price",
        type="primary",
        use_container_width=True
    ):
        if Model is None or Version is None:
            st.error("Please select a valid Brand, Model and Version.")
            st.stop()

        # --------------------------------------
        # Feature Engineering
        # --------------------------------------

        Car_age = 2020 - Year

        # --------------------------------------
        # Owner Mapping Encoding
        # --------------------------------------

        Owner_encoded = Owner_Mapping[Owner]

        # --------------------------------------
        # Frequency Encoding
        # --------------------------------------

        Brand_encoded = Brand_Freq[Brand]
        Model_encoded = Model_Freq[Model]
        Version_encoded = Version_Freq[Version]

        # --------------------------------------
        # One-Hot Encoding
        # --------------------------------------

        Fuel_Diesel = 1 if Fuel == "Diesel" else 0
        Fuel_LPG = 1 if Fuel == "LPG" else 0
        Fuel_Petrol = 1 if Fuel == "Petrol" else 0

        Seller_Type_Individual = (
            1 if Seller_Type == "Individual" else 0
        )

        Seller_Type_Trustmark = (
            1 if Seller_Type == "Trustmark Dealer" else 0
        )

        Transmission_Manual = (
            1 if Transmission == "Manual" else 0
        )

        # ======================================
        # 7. CREATE MODEL INPUT DATAFRAME
        # ======================================

        input_data = pd.DataFrame({

            "Km_Driven": [Km_Driven],

            "Mileage(Kmpl)": [Mileage],

            "Engine": [Engine],

            "Max_Power": [Max_Power],

            "Torque(Nm)": [Torque],

            "Seats": [Seats],

            "Car_age": [Car_age],

            "Km_Per_Year": [Km_Per_Year],

            "Fuel_Diesel": [Fuel_Diesel],

            "Fuel_LPG": [Fuel_LPG],

            "Fuel_Petrol": [Fuel_Petrol],

            "Seller_Type_Individual": [
                Seller_Type_Individual
            ],

            "Seller_Type_Trustmark Dealer": [
                Seller_Type_Trustmark
            ],

            "Transmission_Manual": [
                Transmission_Manual
            ],

            "Owner_encoded": [Owner_encoded],

            "Brand_encoded": [Brand_encoded],

            "Model_encoded": [Model_encoded],

            "Version_encoded": [Version_encoded]

        })

        # ======================================
        # 8. PREDICTION
        # ======================================

        try:

            prediction = model.predict(input_data)[0]

            # If the model was trained using log1p(y),
            # convert prediction back to original price.

            prediction = np.expm1(prediction)

            # Display predicted price

            st.success("Prediction Completed Successfully!")

            st.markdown("### Estimated Selling Price")

            st.markdown(
                f"""
                <div style="
                    background-color: #e8f5e9;
                    padding: 25px;
                    border-radius: 12px;
                    text-align: center;
                ">
                    <h2 style="color: #1b5e20;">
                        ₹ {prediction:,.0f}
                    </h2>
                    <p style="color: #333;">
                        Estimated Used Car Selling Price
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            # ----------------------------------
            # Display entered car information
            # ----------------------------------

            with st.expander("View Car Details"):

                st.dataframe(
                    input_data,
                    use_container_width=True
                )

        except Exception as e:

            st.error(f"Prediction Error: {e}")




