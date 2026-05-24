import streamlit as st

# Configure the Streamlit page
st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

try:
    local_css("assets/style.css")
except FileNotFoundError:
    st.warning("CSS file not found. Ensure you are running from the project root.")

from components.sidebar import load_sidebar

def main():
    load_sidebar(default_index=3)
    
    st.markdown("<h1 class='hero-title'>About This Project</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Graduation Project 2026 - Information Technology Department</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class='glass-card'>
            <h3 style='color: #00ADB5; margin-top: 0;'>Project Abstract</h3>
            <p style='line-height: 1.8; color: #EEEEEE;'>
                The "Public Mood Detection" system is designed to provide real-time emotional analysis
                in public spaces or private applications. By combining Natural Language Processing (NLP) 
                for textual data and Computer Vision (CV) for facial expressions, the system offers a 
                comprehensive view of the subject's emotional state.
            </p>
            <p style='line-height: 1.8; color: #EEEEEE;'>
                This UI serves as the front-end dashboard for interacting with the backend machine learning
                models. It is built to be modern, responsive, and highly intuitive, utilizing a dark-themed
                glassmorphism design language suitable for AI applications.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class='glass-card'>
            <h3 style='color: #00ADB5; margin-top: 0;'>Technologies Used</h3>
            <div style='display: flex; gap: 10px; flex-wrap: wrap; margin-top: 15px;'>
                <span style='background: rgba(0, 173, 181, 0.2); border: 1px solid #00ADB5; padding: 8px 15px; border-radius: 20px; font-weight: 600;'>Python</span>
                <span style='background: rgba(0, 173, 181, 0.2); border: 1px solid #00ADB5; padding: 8px 15px; border-radius: 20px; font-weight: 600;'>Streamlit</span>
                <span style='background: rgba(0, 173, 181, 0.2); border: 1px solid #00ADB5; padding: 8px 15px; border-radius: 20px; font-weight: 600;'>Plotly</span>
                <span style='background: rgba(0, 173, 181, 0.2); border: 1px solid #00ADB5; padding: 8px 15px; border-radius: 20px; font-weight: 600;'>Custom CSS</span>
                <span style='background: rgba(255, 255, 255, 0.1); border: 1px dashed rgba(255,255,255,0.3); padding: 8px 15px; border-radius: 20px; font-weight: 600; color: #A0AAB2;'>TensorFlow (Backend)</span>
                <span style='background: rgba(255, 255, 255, 0.1); border: 1px dashed rgba(255,255,255,0.3); padding: 8px 15px; border-radius: 20px; font-weight: 600; color: #A0AAB2;'>OpenCV (Backend)</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class='glass-card'>
            <h3 style='color: #00ADB5; margin-top: 0;'>Project Team</h3>
            
            <div style='display: flex; align-items: center; margin-bottom: 15px; background: rgba(255,255,255,0.05); padding: 10px; border-radius: 10px;'>
                <div style='width: 50px; height: 50px; border-radius: 50%; background: #00ADB5; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; margin-right: 15px;'>👨‍💻</div>
                <div>
                    <h4 style='margin: 0; color: #EEEEEE;'>Student 1</h4>
                    <p style='margin: 0; font-size: 0.8rem; color: #00ADB5;'>Frontend UI/UX Designer</p>
                </div>
            </div>
            
            <div style='display: flex; align-items: center; margin-bottom: 15px; background: rgba(255,255,255,0.05); padding: 10px; border-radius: 10px;'>
                <div style='width: 50px; height: 50px; border-radius: 50%; background: #4da6ff; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; margin-right: 15px;'>👩‍🔬</div>
                <div>
                    <h4 style='margin: 0; color: #EEEEEE;'>Student 2</h4>
                    <p style='margin: 0; font-size: 0.8rem; color: #4da6ff;'>Machine Learning Engineer</p>
                </div>
            </div>
            
            <div style='display: flex; align-items: center; margin-bottom: 15px; background: rgba(255,255,255,0.05); padding: 10px; border-radius: 10px;'>
                <div style='width: 50px; height: 50px; border-radius: 50%; background: #FFDC00; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; margin-right: 15px;'>👨‍🎓</div>
                <div>
                    <h4 style='margin: 0; color: #EEEEEE;'>Student 3</h4>
                    <p style='margin: 0; font-size: 0.8rem; color: #FFDC00;'>Backend Integration</p>
                </div>
            </div>
            
            <hr style='border: 1px solid rgba(255,255,255,0.1);'>
            <div style='text-align: center; color: #A0AAB2; font-size: 0.9rem;'>
                Supervised by: Dr. Placeholder
            </div>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
