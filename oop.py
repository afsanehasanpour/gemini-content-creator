import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Technical AI Creator", page_icon="🤖")

st.title("🤖 Technical AI Content Creator")
st.markdown("This app uses **Gemini AI** to generate professional content.")

st.sidebar.header("Configuration")
api_key = st.sidebar.text_input("Enter your Gemini API Key:", type="password")

topic = st.text_input("Content Topic / Prompt:", placeholder="e.g., Advantages of Generative AI")

if st.button("Generate Content ✨"):
    if not api_key:
        st.sidebar.error("API Key is required!")
    elif not topic:
        st.warning("Please enter a topic.")
    else:
        try:
            genai.configure(api_key=api_key)

            # --- SMART MODEL SELECTION ---
            # This part automatically finds a working model for you
            available_models = [m for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]

            if not available_models:
                st.error("No models found for this API Key.")
            else:
                selected_model_name = available_models[0].name
                st.caption(f"Connected using: {selected_model_name}")

                model = genai.GenerativeModel(selected_model_name)

                with st.spinner('Generating...'):
                    response = model.generate_content(topic)
                    st.success("Success!")
                    st.info(response.text)

                    st.download_button("Download Results", response.text, file_name="ai_output.txt")

        except Exception as e:
            st.error(f"Error: {e}")

st.markdown("---")
st.caption("Developed by Afsaneh Hasanpour Karizaki")
