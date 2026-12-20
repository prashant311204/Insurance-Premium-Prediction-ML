import os

import requests
import streamlit as st


API_BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")
API_URL = (
    API_BASE_URL
    if API_BASE_URL.endswith("/predict")
    else f"{API_BASE_URL}/predict"
)

OCCUPATIONS = {
    "Private sector employee": "private_job",
    "Government employee": "government_job",
    "Business owner": "business_owner",
    "Freelancer": "freelancer",
    "Student": "student",
    "Retired": "retired",
    "Not currently employed": "unemployed",
}

st.set_page_config(
    page_title="Insurance Premium Predictor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #152238;
        --muted: #64748b;
        --teal: #12b8a6;
        --line: #e4eaf1;
        --surface: #ffffff;
    }
    html, body, [class*="css"] { font-family: 'Segoe UI', 'Aptos', sans-serif; }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #f1f6fb 0%, #f7f9fc 42%, #f7f9fc 100%);
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stDecoration"] { display: none; }
    .block-container { max-width: 1180px; padding: 2rem 2rem 3.2rem; }
    .hero {
        position: relative;
        overflow: hidden;
        padding: 2.15rem 2.4rem 2.05rem;
        border-radius: 24px;
        color: #fff;
        background: linear-gradient(118deg, #11233c 0%, #17395a 64%, #126e78 130%);
        box-shadow: 0 18px 46px rgba(21, 42, 67, .15);
        margin-bottom: 1.4rem;
    }
    .hero:after {
        content: "";
        position: absolute;
        width: 310px; height: 310px;
        right: -72px; top: -175px;
        border: 1px solid rgba(255,255,255,.15);
        border-radius: 50%;
        box-shadow: 0 0 0 42px rgba(255,255,255,.035), 0 0 0 86px rgba(255,255,255,.025);
    }
    .hero-kicker {
        display: inline-flex; align-items: center; gap: .5rem;
        color: #8de6dc; font-size: .75rem; font-weight: 700;
        letter-spacing: .12em; text-transform: uppercase;
    }
    .hero h1 {
        margin: .7rem 0 .45rem; color: white;
        font-family: 'Segoe UI', 'Aptos', sans-serif; font-size: clamp(2rem, 4vw, 3.1rem);
        font-weight: 800; letter-spacing: -.045em; line-height: 1.13;
    }
    .hero p { max-width: 660px; margin: 0; color: #cfdae8; font-size: 1.02rem; line-height: 1.65; }
    .hero-mark {
        position: absolute; z-index: 1; right: 3rem; bottom: 1.45rem;
        display: grid; place-items: center; width: 76px; height: 76px;
        border: 1px solid rgba(255,255,255,.22); border-radius: 22px;
        background: rgba(255,255,255,.09); font-size: 2rem;
        transform: rotate(5deg);
    }
    .trust-row {
        display: flex; flex-wrap: wrap; gap: .55rem 1.25rem;
        margin-top: 1.15rem; color: #e0e9f4; font-size: .8rem;
    }
    .trust-item { display: inline-flex; gap: .38rem; align-items: center; }
    .section-heading {
        margin: .25rem 0 .8rem; color: #26364c;
        font-family: 'Segoe UI', 'Aptos', sans-serif; font-size: 1.05rem; font-weight: 800;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--surface); border: 1px solid var(--line);
        border-radius: 19px; box-shadow: 0 8px 26px rgba(33, 55, 80, .045);
    }
    .panel-intro { color: var(--muted); font-size: .88rem; margin: -.25rem 0 1.1rem; }
    div[data-testid="stTextInput"] label,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stSelectbox"] label,
    div[data-testid="stRadio"] label { color: #33445b; font-weight: 600; }
    div[data-testid="stNumberInput"] input,
    div[data-testid="stTextInput"] input {
        color: #152238 !important;
        -webkit-text-fill-color: #152238 !important;
        caret-color: #152238;
        border-radius: 10px; border-color: #dce5ef; background: #ffffff;
    }
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
        color: #152238 !important;
        border-radius: 10px; border-color: #dce5ef; background: #ffffff;
    }
    div[data-testid="stSelectbox"] [data-baseweb="select"] input,
    div[data-testid="stSelectbox"] [data-baseweb="select"] span {
        color: #152238 !important;
        -webkit-text-fill-color: #152238 !important;
    }
    div[data-testid="stFormSubmitButton"] button {
        min-height: 3rem; border: 0; border-radius: 11px;
        color: white; font-weight: 700; letter-spacing: .01em;
        background: linear-gradient(100deg, #0f9f91, #0c847f);
        box-shadow: 0 7px 18px rgba(15, 159, 145, .2);
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        color: white; border: 0; background: linear-gradient(100deg, #0d8d82, #096f72);
    }
    .result-empty {
        min-height: 294px; display: flex; flex-direction: column;
        justify-content: center; padding: 1.5rem; border: 1px dashed #cdd8e4;
        border-radius: 16px; background: #f9fbfd; text-align: center;
    }
    .result-empty-icon {
        width: 58px; height: 58px; display: grid; place-items: center;
        margin: 0 auto .9rem; border-radius: 18px; background: #e7f7f5; font-size: 1.6rem;
    }
    .result-empty h3 { margin: 0 0 .35rem; color: var(--ink); font-family: 'Segoe UI', 'Aptos', sans-serif; }
    .result-empty p { margin: 0; color: var(--muted); font-size: .9rem; line-height: 1.55; }
    .result-card {
        min-height: 294px; display: flex; flex-direction: column; justify-content: center;
        padding: 1.55rem; border: 1px solid; border-radius: 16px;
    }
    .result-card.low { color: #176e59; background: #effaf5; border-color: #cceedd; }
    .result-card.medium { color: #835c13; background: #fff8e8; border-color: #f6e4b3; }
    .result-card.high { color: #a23e4e; background: #fff1f2; border-color: #f5d1d6; }
    .result-eyebrow { font-size: .73rem; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; opacity: .8; }
    .result-card h2 { margin: .55rem 0 .25rem; color: inherit; font-family: 'Segoe UI', 'Aptos', sans-serif; font-size: 2.35rem; font-weight: 800; letter-spacing: -.04em; }
    .result-card p { margin: 0; color: #435269; font-size: .92rem; line-height: 1.6; }
    .result-badge {
        display: inline-flex; width: fit-content; margin-top: 1.2rem; padding: .45rem .72rem;
        border: 1px solid currentColor; border-radius: 999px; font-size: .78rem; font-weight: 700;
        background: rgba(255,255,255,.58);
    }
    .guide-card { padding: 1rem 1.15rem; border: 1px solid var(--line); border-radius: 14px; background: white; }
    .guide-title { margin: 0 0 .6rem; color: #34445a; font-size: .8rem; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; }
    .guide-line { display: flex; gap: .65rem; align-items: flex-start; margin: .52rem 0; color: #64748b; font-size: .82rem; line-height: 1.5; }
    .guide-dot { width: .55rem; height: .55rem; flex: 0 0 .55rem; margin-top: .32rem; border-radius: 50%; }
    .footer { padding-top: 1rem; color: #8794a6; font-size: .76rem; text-align: center; }
    @media (max-width: 700px) {
        .block-container { padding: 1rem .8rem 2rem; }
        .hero { padding: 1.55rem 1.25rem; border-radius: 18px; }
        .hero-mark { display: none; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">🛡 &nbsp; Insurance intelligence</div>
      <h1>Understand your premium profile.</h1>
      <p>Enter a few details to get a quick estimate of your insurance premium category, powered by a machine learning model.</p>
      <div class="trust-row">
        <span class="trust-item">✦ &nbsp;Simple, guided inputs</span>
        <span class="trust-item">✦ &nbsp;Results in seconds</span>
        <span class="trust-item">✦ &nbsp;Category-level estimate</span>
      </div>
      <div class="hero-mark">✦</div>
    </section>
    """,
    unsafe_allow_html=True,
)

form_column, result_column = st.columns([1.08, 0.92], gap="large")

with form_column:
    with st.container(border=True):
        st.markdown('<div class="section-heading">Your profile</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="panel-intro">Share a few basics so we can estimate your category.</div>',
            unsafe_allow_html=True,
        )

        with st.form("premium_prediction_form", clear_on_submit=False):
            first_row_left, first_row_right = st.columns(2, gap="medium")
            with first_row_left:
                age = st.number_input(
                    "Age",
                    min_value=1,
                    max_value=119,
                    value=30,
                    step=1,
                    help="Enter your age in years.",
                )
            with first_row_right:
                income_lpa = st.number_input(
                    "Annual income (LPA)",
                    min_value=0.1,
                    value=10.0,
                    step=0.5,
                    help="Income in lakhs per annum.",
                )

            second_row_left, second_row_right = st.columns(2, gap="medium")
            with second_row_left:
                height_cm = st.number_input(
                    "Height (cm)",
                    min_value=50.0,
                    max_value=250.0,
                    value=170.0,
                    step=1.0,
                    help="Height in centimetres.",
                )
            with second_row_right:
                weight = st.number_input(
                    "Weight (kg)",
                    min_value=1.0,
                    value=65.0,
                    step=0.5,
                    help="Weight in kilograms.",
                )

            third_row_left, third_row_right = st.columns(2, gap="medium")
            with third_row_left:
                city = st.text_input("City", value="Mumbai", placeholder="e.g. Mumbai")
            with third_row_right:
                occupation_label = st.selectbox("Occupation", list(OCCUPATIONS))

            smoking_choice = st.radio(
                "Do you smoke?",
                options=["No", "Yes"],
                horizontal=True,
                help="Choose the option that best describes you.",
            )

            submitted = st.form_submit_button(
                "Get my estimate  →", use_container_width=True
            )

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

if submitted:
    if not city.strip():
        st.session_state.prediction_error = "Please enter your city to continue."
        st.session_state.prediction_result = None
    else:
        payload = {
            "age": int(age),
            "weight": float(weight),
            "height": float(height_cm) / 100,
            "income_lpa": float(income_lpa),
            "smoker": smoking_choice == "Yes",
            "city": city.strip(),
            "occupation": OCCUPATIONS[occupation_label],
        }
        try:
            with st.spinner("Calculating your estimate..."):
                response = requests.post(API_URL, json=payload, timeout=(5, 90))
            response.raise_for_status()
            result = response.json()
            category = str(result.get("predicted_category", "")).strip().title()
            if category not in {"Low", "Medium", "High"}:
                raise ValueError("The API returned an unrecognized premium category.")
            st.session_state.prediction_result = category
            st.session_state.prediction_error = None
        except requests.exceptions.ConnectionError:
            st.session_state.prediction_result = None
            st.session_state.prediction_error = (
                "We could not reach the prediction service. Please try again in a moment."
            )
        except requests.exceptions.Timeout:
            st.session_state.prediction_result = None
            st.session_state.prediction_error = (
                "The prediction service took too long to respond. Please try again."
            )
        except requests.exceptions.HTTPError as error:
            st.session_state.prediction_result = None
            st.session_state.prediction_error = (
                f"The prediction service returned an error ({error.response.status_code})."
            )
        except (ValueError, requests.exceptions.JSONDecodeError) as error:
            st.session_state.prediction_result = None
            st.session_state.prediction_error = str(error)

    if st.session_state.get("prediction_error"):
        st.error(st.session_state.prediction_error)

with result_column:
    with st.container(border=True):
        st.markdown('<div class="section-heading">Your estimate</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="panel-intro">Your result will appear here after you submit the form.</div>',
            unsafe_allow_html=True,
        )

        category = st.session_state.get("prediction_result")
        if category:
            category_key = category.lower()
            descriptions = {
                "Low": "Your profile falls in the lower estimated premium category.",
                "Medium": "Your profile falls in the moderate estimated premium category.",
                "High": "Your profile falls in the higher estimated premium category.",
            }
            icons = {"Low": "↘", "Medium": "◆", "High": "↗"}
            st.markdown(
                f"""
                <div class="result-card {category_key}">
                  <div class="result-eyebrow">Predicted premium category</div>
                  <h2>{icons[category]} &nbsp;{category}</h2>
                  <p>{descriptions[category]}</p>
                  <span class="result-badge">Model estimate · Category only</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="result-empty">
                  <div class="result-empty-icon">✦</div>
                  <h3>Ready when you are</h3>
                  <p>Complete the profile and select <strong>Get my estimate</strong> to see your predicted category.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown(
            """
            <div class="guide-card">
              <div class="guide-title">A quick note about your result</div>
              <div class="guide-line"><span class="guide-dot" style="background:#1aa887"></span><span>The model returns a category: Low, Medium, or High.</span></div>
              <div class="guide-line"><span class="guide-dot" style="background:#e4ae40"></span><span>This is an estimate, not a quote or a guaranteed insurance price.</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown(
    '<div class="footer">Insurance Premium Prediction &nbsp;·&nbsp; ML-powered category estimate</div>',
    unsafe_allow_html=True,
)
