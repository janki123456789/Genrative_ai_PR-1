import os, time
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
MODEL_ID = os.getenv("MODEL_ID", "gemini-3.5-flash-lite")

st.set_page_config(page_title="Hello Prompt Lab")
st.title("Hello, Prompt Lab")

if "calls" not in st.session_state:         
    st.session_state.calls = 0

name = st.text_input("Your name", "student")
tone = st.selectbox("Tone", ["friendly", "formal", "funny"])
max_words = st.slider("Max words", 5, 60, 20)

if st.button("Ask Gemini"):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        st.error("GEMINI_API_KEY is missing in .env")
    else:
        client = genai.Client(api_key=key)
        t0 = time.perf_counter()
        r = client.models.generate_content(
            model=MODEL_ID,
            contents=f"Write a {tone} greeting for {name} in at most {max_words} words.")
        st.session_state.calls += 1
        st.write(r.text)
        u = r.usage_metadata
        st.caption(f"input tokens: {u.prompt_token_count} | output tokens: {u.candidates_token_count} | "
                   f"{time.perf_counter() - t0:.2f}s")

st.write("Gemini calls this session:", st.session_state.calls)
