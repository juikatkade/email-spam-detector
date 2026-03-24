import streamlit as st
import pickle

# Load model and vectorizer
model = pickle.load(open('model.pkl', 'rb'))
cv = pickle.load(open('vectorizer.pkl', 'rb'))

# Page configuration
st.set_page_config(page_title="Email Spam Detector", layout="centered")

# Custom CSS for professional aesthetic + label styling
st.markdown("""
<style>
/* App background */
.stApp {
    background: linear-gradient(135deg, #fdf6f0, #f0f4f8);
    color: #1b1b1b;
    font-family: 'Helvetica Neue', Arial, sans-serif;
}

/* Title styling */
h1 {
    color: #2b2b2b;
    font-weight: 800;
    font-size: 42px;
    text-align: center;
    margin-bottom: 5px;
}

/* Subtitle / description */
.stMarkdown p {
    color: #3a3a3a;
    font-size: 18px;
}

/* Text area styling */
.stTextArea textarea {
    font-size: 16px;
    color: #1b1b1b;
    background-color: #ffffff;
    border: 1px solid #cfcfcf;
    border-radius: 12px;
    padding: 12px;
    box-shadow: 0px 2px 6px rgba(0,0,0,0.08);
}

/* Label above text area */
label[for="stTextArea"] {
    font-size: 18px;
    font-weight: 600;
    color: #2b2b2b;
    margin-bottom: 6px;
    display: block;
}

/* Cursor styling: black */
.stTextArea textarea:focus {
    outline: 2px solid #1b1b1b;
    caret-color: #000000;
    box-shadow: 0 0 5px rgba(0,0,0,0.1);
}

/* Button styling */
.stButton>button {
    background-color: #ff6f61;
    color: #ffffff;
    font-size: 18px;
    height: 50px;
    border-radius: 12px;
    font-weight: 600;
    transition: background 0.3s;
}

.stButton>button:hover {
    background-color: #e65c50;
}

/* Spam / Not Spam messages with emoji */
.stSuccess p {
    font-weight: bold;
    color: #006400; /* Dark green */
    font-size: 20px;
    text-align: center;
}
.stSuccess p::before {
    content: "✅ ";
}

.stError p {
    font-weight: bold;
    color: #8B0000; /* Dark red */
    font-size: 20px;
    text-align: center;
}
.stError p::before {
    content: "🚨 ";
}

.stWarning p {
    font-weight: bold;
    color: #FF8C00; /* Dark orange */
    font-size: 20px;
    text-align: center;
}
.stWarning p::before {
    content: "⚠️ ";
}

/* Center all content */
.css-1d391kg {
    display: flex;
    flex-direction: column;
    align-items: center;
}
</style>
""", unsafe_allow_html=True)

# Title and description
st.title("Email Spam Detector")
st.write("📝 Enter your email content below to check if it is **Spam** or **Not Spam**.")

# Input area with label (label will now be visible and styled)
user_input = st.text_area("Enter your email content", height=180)

# Predict button
if st.button("Check Email"):
    if not user_input.strip():
        st.warning("⚠️ Please enter some email text!")
    else:
        transformed_input = cv.transform([user_input])
        prediction = model.predict(transformed_input)

        if prediction[0] == 1:
            st.error("This email is classified as **Spam**")
        else:
            st.success("This email is classified as **Not Spam**")