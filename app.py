import streamlit as st
import pickle

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Sentiment Analyzer",
    page_icon="💬",
    layout="centered"
)

# ----------------------------
# Load Model + Assets
# ----------------------------
@st.cache_resource
def load_assets():
    with open("logistic_model.pkl", "rb") as f:
        model = pickle.load(f)

    with open("tfidf_vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)

    with open("label_mapping.pkl", "rb") as f:
        label_map = pickle.load(f)   # number → emotion

    return model, vectorizer, label_map

model, vectorizer, label_map = load_assets()

# ----------------------------
# Emoji Mapping (UI only)
# ----------------------------
emoji_map = {
    "joy": "😊",
    "anger": "😡",
    "sadness": "😢",
    "fear": "😨",
    "love": "❤️",
    "surprise": "😲"
}

# ----------------------------
# Custom Styling
# ----------------------------
st.markdown("""
    <style>
        .title {
            text-align: center;
            font-size: 42px;
            font-weight: bold;
            color: #4CAF50;
        }
        .subtitle {
            text-align: center;
            color: #BBBBBB;
            margin-bottom: 25px;
        }
        .result-box {
            margin-top: 25px;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            font-size: 24px;
            font-weight: bold;
            background: linear-gradient(90deg, #1f4037, #99f2c8);
            color: black;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------
st.markdown('<div class="title">💬 Sentiment Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Detect emotions from text using Machine Learning</div>', unsafe_allow_html=True)

# ----------------------------
# Input
# ----------------------------
user_input = st.text_area("Enter your text:", height=150)

# ----------------------------
# Prediction
# ----------------------------
if st.button("Analyze 🚀"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        # Transform
        transformed = vectorizer.transform([user_input])

        # Predict number
        pred_num = model.predict(transformed)[0]

        # Convert to emotion label
        prediction = label_map.get(pred_num, "Unknown")

        # Confidence
        prob = model.predict_proba(transformed).max()

        # Emoji
        emoji = emoji_map.get(prediction, "")

        # Display
        st.markdown(f"""
            <div class="result-box">
                {emoji} {prediction.upper()} <br><br>
                Confidence: {round(prob * 100, 2)}%
            </div>
        """, unsafe_allow_html=True)

# ----------------------------
# Footer
# ----------------------------
st.markdown("---")
st.markdown("Built with Streamlit 🚀")