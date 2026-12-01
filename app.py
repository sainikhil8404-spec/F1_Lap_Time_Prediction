# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib
# import tensorflow as tf

# # Page configuration
# st.set_page_config(
#     page_title="F1 Lap Time Predictor",
#     page_icon="🏎️",
#     layout="centered"
# )

# st.title("🏎️ Formula 1 Lap Time Prediction")
# st.write("Enter the race and telemetry parameters below to predict the lap time using the trained ANN model.")

# # Load the saved preprocessor and Keras model (cached for performance)
# @st.cache_resource
# def load_artifacts():
#     preprocessor = joblib.load("Preprocessor.pkl")
#     model = tf.keras.models.load_model("Lap_time.keras")
#     return preprocessor, model

# try:
#     preprocessor, model = load_artifacts()
# except Exception as e:
#     st.error(f"Error loading model or preprocessor: {e}")
#     st.stop()

# # Helper to inspect expected feature names from the preprocessor (optional display)
# with st.expander("View Expected Model Input Columns"):
#     if hasattr(preprocessor, "feature_names_in_"):
#         st.write(list(preprocessor.feature_names_in_))
#     else:
#         st.info("Feature names metadata not stored in Preprocessor.pkl. Check your notebook for exact column names.")

# st.subheader("Input Parameters")

# # -------------------------------------------------------------------------
# # TODO: Update the input fields below to match the exact feature names,
# # data types, and categories used when fitting Preprocessor.pkl in
# # 'Final project file.ipynb'.
# # -------------------------------------------------------------------------
# col1, col2 = st.columns(2)

# with col1:
#     year = st.number_input("Season Year", min_value=2010, max_value=2026, value=2023, step=1)
#     round_num = st.number_input("Race Round", min_value=1, max_value=24, value=1, step=1)
#     lap = st.number_input("Lap Number", min_value=1, max_value=80, value=15, step=1)
#     position = st.number_input("Track Position", min_value=1, max_value=22, value=3, step=1)

# with col2:
#     circuit = st.text_input("Circuit / Track Name", value="monza")
#     driver = st.text_input("Driver Ref / Code", value="max_verstappen")
#     constructor = st.text_input("Constructor / Team", value="red_bull")
#     tyre_compound = st.selectbox("Tyre Compound", ["SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"])

# # Construct input DataFrame (column names MUST match training DataFrame)
# input_data = pd.DataFrame({
#     "year": [year],
#     "round": [round_num],
#     "lap": [lap],
#     "position": [position],
#     "circuitRef": [circuit],
#     "driverRef": [driver],
#     "constructorRef": [constructor],
#     "compound": [tyre_compound],
# })

# # Predict button
# if st.button("Predict Lap Time", type="primary", use_container_width=True):
#     try:
#         # Preprocess the input
#         processed_input = preprocessor.transform(input_data)
        
#         # Make prediction
#         prediction = model.predict(processed_input)
#         predicted_seconds = float(prediction[0][0])

#         # Convert seconds to MM:SS.mmm format
#         minutes = int(predicted_seconds // 60)
#         seconds = predicted_seconds % 60

#         st.success(f"### Predicted Lap Time: **{minutes}:{seconds:06.3f}** ({predicted_seconds:.3f} seconds)")
#     except Exception as e:
#         st.error(f"Prediction failed. Ensure input columns match training data.\n\nDetails: {e}")



# # import streamlit as st
# # import pandas as pd
# # import numpy as np
# # import joblib
# # import tensorflow as tf

# # st.set_page_config(page_title="F1 Best Tyre & Lap Time Predictor", page_icon="🏎️", layout="centered")

# # st.title("🏎️ F1 Tyre Strategy & Lap Time Predictor")
# # st.write("Enter race conditions below to predict lap times across **all tyre compounds** and find the fastest option.")

# # # 1. Load Model, Preprocessor, and Dataset Defaults
# # @st.cache_resource
# # def load_assets():
# #     preprocessor = joblib.load("Preprocessor.pkl")
# #     model = tf.keras.models.load_model("Lap_time.keras")
# #     try:
# #         df = pd.read_csv("formula1_after_2010.csv")
# #     except Exception:
# #         df = None
# #     return preprocessor, model, df

# # preprocessor, model, df_ref = load_assets()

# # # Helper to load unique dropdown values from CSV if available
# # def get_options(col_candidates, fallback):
# #     if df_ref is not None:
# #         for col in col_candidates:
# #             if col in df_ref.columns:
# #                 vals = sorted(df_ref[col].dropna().unique().tolist())
# #                 if vals:
# #                     return vals
# #     return fallback

# # # 2. User Input Form (The 7 Requested Features)
# # st.subheader("Race & Track Conditions")

# # col1, col2 = st.columns(2)

# # with col1:
# #     track_name = st.selectbox(
# #         "Track Name",
# #         get_options(["Circuit", "circuit_name", "Track", "track_name"], ["Monza", "Silverstone", "Spa", "Monaco", "Bahrain", "Suzuka"])
# #     )
# #     formula_category = st.selectbox(
# #         "Formula Category",
# #         get_options(["Formula_category_x", "Formula_category", "formula_category"], ["Formula1", "Formula2", "Formula3"])
# #     )
# #     year = st.number_input("Year of Racing", min_value=2010, max_value=2026, value=2024, step=1)
# #     track_status = st.selectbox(
# #         "Track Status",
# #         get_options(["Formula_Track_Condition", "Track_Status", "track_status"], ["Dry", "Wet"])
# #     )

# # with col2:
# #     temp = st.number_input("Temperature (°C)", min_value=-5.0, max_value=60.0, value=26.0, step=0.5)
# #     weather = st.selectbox(
# #         "Weather",
# #         get_options(["Weather", "weather", "Weather_Condition"], ["Clear", "Sunny", "Cloudy", "Light Rain", "Heavy Rain"])
# #     )
# #     wind = st.number_input("Wind Speed (km/h)", min_value=0.0, max_value=120.0, value=12.0, step=0.5)

# # # 3. Map User Inputs to Exact Preprocessor Columns
# # def build_feature_row(tyre_name):
# #     # Start with baseline median/mode values from dataset for any extra columns
# #     row = {}
# #     if df_ref is not None:
# #         for col in df_ref.columns:
# #             if pd.api.types.is_numeric_dtype(df_ref[col]):
# #                 row[col] = df_ref[col].median()
# #             else:
# #                 mode_val = df_ref[col].mode()
# #                 row[col] = mode_val[0] if not mode_val.empty else ""

# #     # Map your 7 inputs + Tyre to common column naming variations
# #     mappings = {
# #         track_name: ["Circuit", "circuit_name", "Track", "track_name", "circuitRef"],
# #         formula_category: ["Formula_category_x", "Formula_category", "formula_category"],
# #         year: ["Year", "year", "Season", "season"],
# #         track_status: ["Formula_Track_Condition", "Track_Status", "track_status", "Condition"],
# #         temp: ["Temperature", "Temp", "Track_Temp", "Air_Temp", "Temp_C", "Temperature_C"],
# #         weather: ["Weather", "weather", "Weather_Condition"],
# #         wind: ["Wind", "Wind_Speed", "wind_speed", "Wind_kmh"],
# #         tyre_name: ["Tire_Compound", "Tyre_Compound", "Tire", "Tyre", "Compound", "compound"]
# #     }

# #     for val, possible_cols in mappings.items():
# #         for c in possible_cols:
# #             row[c] = val

# #     row_df = pd.DataFrame([row])

# #     # Align strictly to the columns Preprocessor.pkl was fitted on
# #     if hasattr(preprocessor, "feature_names_in_"):
# #         expected_cols = list(preprocessor.feature_names_in_)
# #         for col in expected_cols:
# #             if col not in row_df.columns:
# #                 row_df[col] = 0
# #         row_df = row_df[expected_cols]

# #     return row_df

# # # 4. Predict Across All Tyres & Rank Fastest to Slowest
# # if st.button("Find Best Tyre & Predict Lap Times", type="primary", use_container_width=True):
# #     tyre_options = get_options(
# #         ["Tire_Compound", "Tyre_Compound", "Compound", "compound"],
# #         ["Soft", "Medium", "Hard", "Intermediate", "Wet"]
# #     )

# #     results = []
# #     try:
# #         for tyre in tyre_options:
# #             input_df = build_feature_row(tyre)
# #             X_processed = preprocessor.transform(input_df)
# #             pred_seconds = float(model.predict(X_processed, verbose=0)[0][0])

# #             mins = int(pred_seconds // 60)
# #             secs = pred_seconds % 60
# #             formatted_time = f"{mins}:{secs:06.3f}" if mins > 0 else f"{secs:.3f}s"

# #             results.append({
# #                 "Tyre Compound": tyre,
# #                 "Predicted Time (s)": round(pred_seconds, 3),
# #                 "Lap Time (MM:SS.mmm)": formatted_time
# #             })

# #         results_df = pd.DataFrame(results).sort_values("Predicted Time (s)").reset_index(drop=True)
# #         results_df["Delta to Best"] = (results_df["Predicted Time (s)"] - results_df["Predicted Time (s)"].iloc[0]).apply(
# #             lambda x: "FASTEST" if x == 0 else f"+{x:.3f}s"
# #         )

# #         # Highlight Best Tyre
# #         best_tyre = results_df.iloc[0]["Tyre Compound"]
# #         best_time = results_df.iloc[0]["Lap Time (MM:SS.mmm)"]
# #         best_sec = results_df.iloc[0]["Predicted Time (s)"]

# #         st.success(f"### 🏆 Best Tyre: **{best_tyre}** — Fastest Time: **{best_time}** ({best_sec}s)")

# #         # Display All Tyres Comparison Table
# #         st.subheader("All Tyres Lap Time Comparison")
# #         st.dataframe(results_df, use_container_width=True, hide_index=True)

# #     except Exception as e:
# #         st.error(f"Prediction error: {e}")
# #         if hasattr(preprocessor, "feature_names_in_"):
# #             st.info(f"Columns expected by Preprocessor.pkl: {list(preprocessor.feature_names_in_)}")


import pickle
import numpy as np
import pandas as pd
import streamlit as st
from tensorflow.keras.models import load_model

st.set_page_config(page_title="F1 Best Tyre & Lap Time Predictor", page_icon="🏎️", layout="centered")

st.title("🏎️ F1 Tyre Strategy & Lap Time Predictor")
st.write("Enter race conditions below to predict lap times across **all tyre compounds** and find the fastest option.")

# 1. Load Model, Preprocessor Dictionary, and Dataset Defaults
@st.cache_resource
def load_assets():
    model = load_model("f1_ann_model.keras")
    with open("f1_preprocessors.pkl", "rb") as f:
        artifacts = pickle.load(f)
    try:
        df = pd.read_csv("formula1_after_2010.csv")
    except Exception:
        df = None
    return model, artifacts, df

model, artifacts, df_ref = load_assets()
preprocessor = artifacts["preprocessor"]
y_scaler = artifacts["y_scaler"]
feature_columns = artifacts["feature_columns"]

# Custom Pirelli-style SVG Tyre Badges (Soft, Medium, Hard, Intermediate, Wet)
TYRE_SVGS = {
    "Soft": ("#FF2800", "S"),
    "Medium": ("#FFD700", "M"),
    "Hard": ("#F5F5F5", "H"),
    "Intermediate": ("#39B54A", "I"),
    "Wet": ("#0072CE", "W"),
}

def render_tyre_card(tyre_name, lap_time, seconds, delta, is_best=False):
    color, code = TYRE_SVGS.get(tyre_name, ("#CCCCCC", tyre_name[0].upper()))
    border = "2px solid #28a745" if is_best else "1px solid #444"
    badge = "🏆 FASTEST" if is_best else delta

    st.markdown(
        f"""
        <div style="border:{border}; border-radius:12px; padding:12px 8px; text-align:center; background-color:rgba(255,255,255,0.03);">
            <svg width="64" height="64" viewBox="0 0 100 100">
                <circle cx="50" cy="50" r="45" fill="#181818" stroke="#0d0d0d" stroke-width="4"/>
                <circle cx="50" cy="50" r="35" fill="none" stroke="{color}" stroke-width="6"/>
                <circle cx="50" cy="50" r="22" fill="#2b2b2b" stroke="#555" stroke-width="2"/>
                <circle cx="50" cy="50" r="8" fill="#111"/>
                <text x="50" y="55" text-anchor="middle" fill="{color}" font-size="16" font-weight="bold" font-family="Arial">{code}</text>
            </svg>
            <div style="font-weight:700; font-size:15px; margin-top:4px;">{tyre_name}</div>
            <div style="font-size:16px; font-weight:600; color:#fff;">{lap_time}</div>
            <div style="font-size:12px; color:#aaa;">({seconds}s)</div>
            <div style="font-size:12px; font-weight:600; color:{'#28a745' if is_best else '#ff6b6b'}; margin-top:4px;">{badge}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Exact track & category values learned by OneHotEncoder in f1_preprocessors.pkl
TRACK_OPTIONS = [
    "Silverstone", "Algarve", "Aragón", "Assen", "Brno", "Buriram",
    "Catalunya", "Estoril", "Indianapolis", "Jerez", "Laguna Seca",
    "Le Mans", "Losail", "Misano", "Motegi", "Mugello", "Phillip Island",
    "Ricardo Tormo", "Río Hondo", "Sachsenring", "Sepang", "Spielberg", "Texas"
]
CATEGORY_OPTIONS = ["Formula1", "Formula2", "Formula3"]
TRACK_STATUS_OPTIONS = ["Dry", "Wet"]
WEATHER_OPTIONS = ["Sunny", "Clear", "Cloudy", "Partly cloudy", "Raining"]

# 2. User Input Form
st.subheader("Race & Track Conditions")

col1, col2 = st.columns(2)

with col1:
    track_name = st.selectbox("Track Name", TRACK_OPTIONS)
    formula_category = st.selectbox("Formula Category", CATEGORY_OPTIONS)
    year = st.number_input("Year of Racing", min_value=2010, max_value=2026, value=2024, step=1)
    track_status = st.selectbox("Track Status", TRACK_STATUS_OPTIONS)

with col2:
    temp = st.number_input("Ambient Temperature (°C)", min_value=-5.0, max_value=60.0, value=26.0, step=0.5)
    track_temp = st.number_input("Track Temperature (°C)", min_value=-5.0, max_value=75.0, value=34.0, step=0.5)
    weather = st.selectbox("Weather", WEATHER_OPTIONS)
    humidity = st.number_input("Humidity (%)", min_value=0, max_value=100, value=50, step=1)

# 3. Map User Inputs to Exact 32 Preprocessor Columns
def build_feature_row(tyre_name):
    row = {}
    if df_ref is not None:
        for col in feature_columns:
            if col in df_ref.columns:
                if pd.api.types.is_numeric_dtype(df_ref[col]):
                    row[col] = df_ref[col].median()
                else:
                    mode_val = df_ref[col].mode()
                    row[col] = mode_val[0] if not mode_val.empty else np.nan
            else:
                row[col] = np.nan
    else:
        # Median/mode defaults extracted directly from fitted f1_preprocessors.pkl
        row = {
            "Formula_category_x": "Formula1",
            "Len_Circuit_inkm": 5.0,
            "Laps": 20.0,
            "Start_Position": 11.0,
            "Formula_Avg_Speed_kmh": 165.45,
            "Formula_Track_Condition": "Dry",
            "Humidity_%": 62.0,
            "Tire_Compound": "Medium",
            "Penalty": np.nan,
            "Champ_Points": 22.0,
            "Champ_Position": 11.0,
            "Session": "Race",
            "race_year": 2018.0,
            "seq": 10.0,
            "position": 10.0,
            "points": 1.0,
            "Formula_shortname": "GBR",
            "circuit_name": "Silverstone",
            "Corners_in_Lap": 15.0,
            "Tire_Degradation_Factor_per_Lap": 0.0025,
            "Pit_Stop_Duration_Seconds": 25.0,
            "Ambient_Temperature_Celsius": 24.0,
            "Track_Temperature_Celsius": 32.0,
            "weather": "Sunny",
            "track": "Dry",
            "air": 21.0,
            "ground": 29.0,
            "starts": 128.0,
            "finishes": 104.0,
            "with_points": 82.0,
            "podiums": 0.0,
            "wins": 0.0,
        }

    # Override with user selections
    row["circuit_name"] = track_name
    row["Formula_category_x"] = formula_category
    row["race_year"] = year
    row["Formula_Track_Condition"] = track_status
    row["track"] = track_status
    row["Ambient_Temperature_Celsius"] = temp
    row["air"] = temp
    row["Track_Temperature_Celsius"] = track_temp
    row["ground"] = track_temp
    row["weather"] = weather
    row["Humidity_%"] = humidity
    row["Tire_Compound"] = tyre_name

    return pd.DataFrame([row])[feature_columns]

# 4. Predict Across All Tyres & Rank Fastest to Slowest
if st.button("Find Best Tyre & Predict Lap Times", type="primary", use_container_width=True):
    tyre_options = ["Soft", "Medium", "Hard", "Intermediate", "Wet"]
    results = []

    try:
        for tyre in tyre_options:
            input_df = build_feature_row(tyre)
            X_processed = preprocessor.transform(input_df)
            pred_scaled = model.predict(X_processed, verbose=0)
            pred_seconds = float(y_scaler.inverse_transform(pred_scaled)[0][0])

            mins = int(pred_seconds // 60)
            secs = pred_seconds % 60
            formatted_time = f"{mins}:{secs:06.3f}" if mins > 0 else f"{secs:.3f}s"

            results.append({
                "Tyre Compound": tyre,
                "Predicted Time (s)": round(pred_seconds, 3),
                "Lap Time (MM:SS.mmm)": formatted_time,
            })

        results_df = pd.DataFrame(results).sort_values("Predicted Time (s)").reset_index(drop=True)
        results_df["Delta to Best"] = (
            results_df["Predicted Time (s)"] - results_df["Predicted Time (s)"].iloc[0]
        ).apply(lambda x: "FASTEST" if x == 0 else f"+{x:.3f}s")

        # Highlight Best Tyre
        best_tyre = results_df.iloc[0]["Tyre Compound"]
        best_time = results_df.iloc[0]["Lap Time (MM:SS.mmm)"]
        best_sec = results_df.iloc[0]["Predicted Time (s)"]

        st.success(f"### 🏆 Best Tyre: **{best_tyre}** — Fastest Time: **{best_time}** ({best_sec}s)")

        # Visual Tyre Cards Grid
        st.subheader("Tyre Compound Visual Comparison")
        cols = st.columns(5)
        for idx, row_res in results_df.iterrows():
            with cols[idx]:
                render_tyre_card(
                    tyre_name=row_res["Tyre Compound"],
                    lap_time=row_res["Lap Time (MM:SS.mmm)"],
                    seconds=row_res["Predicted Time (s)"],
                    delta=row_res["Delta to Best"],
                    is_best=(idx == 0),
                )

        st.markdown("---")
        st.subheader("All Tyres Lap Time Comparison Table")
        st.dataframe(results_df, use_container_width=True, hide_index=True)

    except Exception as e:
        st.error(f"Prediction error: {e}")