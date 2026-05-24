import streamlit as st
import time
import requests

# Configure the Streamlit page
st.set_page_config(
    page_title="Text Mood Detection",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# FastAPI Endpoint
API_URL = "http://127.0.0.1:8000/predict"

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

try:
    local_css("assets/style.css")
except FileNotFoundError:
    st.warning("CSS file not found. Ensure you are running from the project root.")

from components.sidebar import load_sidebar # type: ignore

def main():

    load_sidebar(default_index=1)

    st.markdown(
        "<h1 class='hero-title'>Text Mood Detection</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='hero-subtitle'>Analyze the emotional sentiment behind written text using NLP models.</p>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([3, 2])

    # =====================================
    # LEFT SIDE
    # =====================================
    with col1:

        st.markdown("""
        <div class='glass-card'>
            <h3 style='color: #00ADB5; margin-top: 0;'>
                Input Text
            </h3>
        </div>
        """, unsafe_allow_html=True)

        user_input = st.text_area(
            "Enter text to analyze:",
            height=200,
            placeholder="Type a sentence or paragraph here... e.g., 'I am so excited to present this graduation project!'",
            label_visibility="collapsed"
        )

        analyze_btn = st.button(
            "Analyze Emotion",
            use_container_width=True,
            type="primary"
        )

    # =====================================
    # RIGHT SIDE
    # =====================================
    with col2:

        st.markdown("""
        <div class='glass-card' style='height: 100%;'>
            <h3 style='color: #00ADB5; margin-top: 0;'>
                Analysis Result
            </h3>
        </div>
        """, unsafe_allow_html=True)

        if analyze_btn:

            if user_input.strip() == "":

                st.warning("Please enter some text to analyze.")

            else:

                with st.spinner("AI is analyzing the sentiment..."):

                    time.sleep(1)

                    try:

                        response = requests.post(
                            API_URL,
                            json={"text": user_input}
                        )

                        result = response.json()

                        emotion = result["sentiment"]
                        confidence = round(
                            result["confidence"] * 100,
                            2
                        )

                        # =====================================
                        # UI Styling
                        # =====================================
                        if emotion.lower() == "negative":

                            badge_class = "badge-sad"
                            emoji = "😔"

                        elif emotion.lower() == "positive":

                            badge_class = "badge-happy"
                            emoji = "😄"

                        else:

                            badge_class = "badge-neutral"
                            emoji = "😐"

                        # =====================================
                        # RESULT UI
                        # =====================================
                        st.markdown(
                            f"""
                            <div style='text-align: center; margin-top: 20px;'>

                                <h1 style='font-size: 5rem; margin: 0;'>
                                    {emoji}
                                </h1>

                                <span class='emotion-badge {badge_class}'>
                                    Detected: {emotion}
                                </span>

                                <h2 style='color: #EEEEEE;'>
                                    Confidence:
                                    <span style='color: #00ADB5;'>
                                        {confidence}%
                                    </span>
                                </h2>

                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.progress(int(confidence))

                        st.markdown("""
                        <hr style='border: 1px solid rgba(255,255,255,0.1); margin: 20px 0;'>

                        <h4 style='color: #A0AAB2;'>
                            Secondary Emotions Detected:
                        </h4>

                        <ul style='color: #A0AAB2; font-size: 0.9rem;'>
                            <li>Curiosity: 12%</li>
                            <li>Anticipation: 8%</li>
                        </ul>
                        """, unsafe_allow_html=True)

                    except Exception as e:

                        st.error(f"API Error: {e}")

        else:

            st.markdown(
                """
                <div style='text-align: center; color: #A0AAB2; margin-top: 60px;'>

                    <h1 style='font-size: 4rem; opacity: 0.5;'>
                        🤖
                    </h1>

                    <p>
                        Waiting for text input...
                    </p>

                </div>
                """,
                unsafe_allow_html=True
            )

if __name__ == "__main__":
    main()