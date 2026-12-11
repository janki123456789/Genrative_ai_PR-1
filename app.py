"""Generative AI PR-1 | Prompt Lab
Run: streamlit run app.py
"""

from pathlib import Path
from datetime import datetime
import pandas as pd
import streamlit as st

from llm_utils import build_prompt, generate_text, extract_label, get_settings

# ----------------------------- Page setup -----------------------------
st.set_page_config(
    page_title="Prompt Lab | Generative AI PR-1",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
FEEDBACK_FILE = BASE_DIR / "feedback.csv"

TECHNIQUES = [
    "Zero-shot",
    "One-shot",
    "Few-shot (6)",
    "Role + JSON",
    "Chain-of-thought",
]

# ----------------------------- Styling -----------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #080d1b; color: #eef2ff; }
    [data-testid="stHeader"] { background: rgba(8,13,27,.88); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg,#111a31 0%,#0c1325 100%);
        border-right: 1px solid rgba(148,163,184,.15);
    }
    [data-testid="stSidebar"] * { color: #e5eaf7; }
    .hero {
        padding: 30px 32px; border-radius: 22px; margin: 4px 0 22px;
        background: radial-gradient(circle at 85% 20%,rgba(124,92,255,.38),transparent 32%),
                    linear-gradient(120deg,#17264a 0%,#18213d 48%,#24204b 100%);
        border: 1px solid rgba(167,139,250,.28);
        box-shadow: 0 18px 55px rgba(0,0,0,.22);
    }
    .eyebrow { color:#a5b4fc; font-size:12px; font-weight:800; letter-spacing:2px; text-transform:uppercase; }
    .hero h1 { font-family:'Space Grotesk',sans-serif; font-size: clamp(30px,4vw,46px);
               color:#fff; margin:8px 0 6px; line-height:1.1; }
    .hero p { color:#cbd5e1; font-size:15px; margin:0; max-width:760px; }
    .pill {
        display:inline-block; margin-top:18px; margin-right:8px; padding:6px 11px;
        border-radius:99px; background:rgba(255,255,255,.09); color:#e0e7ff;
        border:1px solid rgba(255,255,255,.12); font-size:11px; font-weight:700;
    }
    .section-title { font-family:'Space Grotesk',sans-serif; font-size:22px; font-weight:700; color:#f8fafc; }
    .subtle { color:#9aa8c2; font-size:13px; }
    .metric-card {
        padding:17px 18px; border-radius:16px; min-height:104px;
        background:linear-gradient(145deg,#151f38,#10182c);
        border:1px solid rgba(148,163,184,.16);
    }
    .metric-label { color:#9eacc7; font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:1px; }
    .metric-value { color:#fff; font-family:'Space Grotesk',sans-serif; font-size:27px; font-weight:700; margin-top:7px; }
    .result-card {
        padding:22px; border-radius:18px; background:linear-gradient(145deg,#172440,#111a30);
        border:1px solid rgba(129,140,248,.24); margin:10px 0;
    }
    .result-label { color:#a5b4fc; font-size:12px; font-weight:800; letter-spacing:1px; text-transform:uppercase; }
    .result-main { color:white; font-family:'Space Grotesk',sans-serif; font-size:30px; font-weight:700; margin:5px 0; }
    div.stButton > button, div.stFormSubmitButton > button {
        border:0; border-radius:11px; padding: .62rem 1.15rem; font-weight:800;
        color:white; background:linear-gradient(100deg,#6366f1,#8b5cf6);
        box-shadow:0 7px 20px rgba(99,102,241,.22);
    }
    div.stButton > button:hover, div.stFormSubmitButton > button:hover {
        color:white; border:0; filter:brightness(1.12); transform:translateY(-1px);
    }
    .stTextArea textarea, .stTextInput input {
        background:#0e172b !important; color:#eef2ff !important; border-radius:12px !important;
        border:1px solid #33415f !important;
    }
    [data-testid="stMetric"] {
        background:#131e35; border:1px solid rgba(148,163,184,.16);
        padding:14px; border-radius:14px;
    }
    .footer { color:#64748b; font-size:12px; text-align:center; padding:24px 0 8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- Helpers -----------------------------
def load_feedback():
    columns = ["timestamp", "technique", "rating", "comment", "source"]
    if FEEDBACK_FILE.exists():
        try:
            data = pd.read_csv(FEEDBACK_FILE)
            for col in columns:
                if col not in data.columns:
                    data[col] = ""
            return data[columns]
        except Exception:
            st.warning("feedback.csv could not be read. A fresh feedback file will be created after the next rating.")
    return pd.DataFrame(columns=columns)


def save_feedback(technique, rating, comment, source):
    row = pd.DataFrame([{
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "technique": technique,
        "rating": int(rating),
        "comment": comment.strip(),
        "source": source,
    }])
    existing = load_feedback()
    updated = pd.concat([existing, row], ignore_index=True)
    updated.to_csv(FEEDBACK_FILE, index=False)


def run_gemini(prompt, temperature, top_p, top_k, max_tokens):
    return generate_text(
        prompt=prompt,
        temperature=temperature,
        top_p=top_p,
        top_k=top_k,
        max_output_tokens=max_tokens,
    )


def metric_card(label, value):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div></div>',
        unsafe_allow_html=True,
    )


def show_generation(result, show_label=False):
    response = str(result.get("text", "")).strip()
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    if show_label:
        label = str(extract_label(response)).strip().lower()
        icons = {"positive": "😊", "negative": "😠", "neutral": "😐", "unclear": "❔"}
        st.markdown('<div class="result-label">Predicted sentiment</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="result-main">{icons.get(label, "❔")} {label.title()}</div>', unsafe_allow_html=True)
    st.markdown("**Gemini response**")
    st.write(response if response else "The model returned an empty response.")
    st.markdown("</div>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Latency", f'{result.get("latency_sec", "—")} sec')
    c2.metric("Input tokens", result.get("input_tokens") if result.get("input_tokens") is not None else "—")
    c3.metric("Output tokens", result.get("output_tokens") if result.get("output_tokens") is not None else "—")
    if result.get("model_id"):
        st.caption(f'Model: {result["model_id"]}')


# ----------------------------- Header -----------------------------
try:
    _, MODEL_ID = get_settings()
except Exception:
    MODEL_ID = "Model settings unavailable"

st.markdown(
    f"""
    <div class="hero">
      <div class="eyebrow">Generative AI · Practical Research 01</div>
      <h1>🧪 Prompt Lab</h1>
      <p>Experiment with prompting techniques, explore Gemini generation settings,
      classify airline feedback and turn user ratings into measurable improvements.</p>
      <span class="pill">✦ GEMINI POWERED</span>
      <span class="pill">✦ PROMPT ENGINEERING</span>
      <span class="pill">✦ FEEDBACK LOOP</span>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## 🧪 Prompt Lab")
    st.caption("Generative AI · PR-1")
    st.markdown("---")
    st.markdown("**Current model**")
    st.code(str(MODEL_ID), language="text")
    st.markdown("---")
    st.markdown("**Quick guide**")
    st.write("1. Try a prompt in Playground.")
    st.write("2. Classify an airline tweet.")
    st.write("3. Rate the result.")
    st.write("4. Review feedback trends.")
    st.markdown("---")
    st.caption("Keep your Gemini API key inside `.env`. Never publish it.")

# Unique keys are used for every widget to avoid duplicate-key/session-state errors.
playground_tab, classifier_tab, dashboard_tab, about_tab = st.tabs([
    "🚀  Playground",
    "✈️  Tweet Classifier",
    "📊  Feedback Dashboard",
    "ℹ️  About",
])

# ============================= PLAYGROUND =============================
with playground_tab:
    st.markdown('<div class="section-title">Prompt Playground</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Test how different prompting styles and sampling parameters change Gemini responses.</p>', unsafe_allow_html=True)

    left, right = st.columns([1.15, 0.85], gap="large")
    with left:
        pl_technique = st.selectbox("Prompting technique", TECHNIQUES, key="pl_technique_v2")
        pl_prompt = st.text_area(
            "Your prompt",
            value="Write a friendly, professional response to an airline customer whose flight was delayed.",
            height=150,
            key="pl_prompt_v2",
        )
        with st.expander("⚙️ Advanced generation settings", expanded=True):
            p1, p2 = st.columns(2)
            pl_temperature = p1.slider("Temperature", 0.0, 1.5, 0.2, 0.1, key="pl_temp_v2",
                                       help="Lower values are more controlled; higher values can be more varied.")
            pl_top_p = p2.slider("Top-P", 0.1, 1.0, 0.9, 0.05, key="pl_top_p_v2")
            p3, p4 = st.columns(2)
            pl_top_k = p3.selectbox("Top-K", [None, 1, 5, 10, 20, 40], index=0,
                                    format_func=lambda x: "Model default" if x is None else str(x),
                                    key="pl_top_k_v2")
            pl_max_tokens = p4.slider("Max output tokens", 32, 1024, 256, 32, key="pl_max_tokens_v2")
        run_playground = st.button("✨ Generate response", key="pl_generate_v2", use_container_width=True)

    with right:
        st.markdown("#### Technique guide")
        guide = {
            "Zero-shot": "Direct instructions without examples.",
            "One-shot": "One labelled example guides the output.",
            "Few-shot (6)": "Six examples demonstrate the expected pattern.",
            "Role + JSON": "Assigns a role and requests structured JSON.",
            "Chain-of-thought": "Encourages careful consideration before the final answer.",
        }
        for name, desc in guide.items():
            if name == pl_technique:
                st.success(f"**{name}**\n\n{desc}")
            else:
                st.markdown(f"**{name}**  \n<small style='color:#94a3b8'>{desc}</small>", unsafe_allow_html=True)
        st.info("Tip: change one setting at a time when comparing outputs.")

    if run_playground:
        if not pl_prompt.strip():
            st.warning("Please enter a prompt before generating.")
        else:
            try:
                final_prompt = build_prompt(pl_prompt.strip(), pl_technique)
                with st.spinner("Gemini is thinking..."):
                    output = run_gemini(final_prompt, pl_temperature, pl_top_p, pl_top_k, pl_max_tokens)
                st.session_state["pl_last_result_v2"] = output
                st.session_state["pl_last_technique_v2"] = pl_technique
            except Exception as e:
                st.error(f"Generation failed: {e}")

    if st.session_state.get("pl_last_result_v2"):
        st.markdown("---")
        st.markdown("#### ✨ Latest output")
        st.caption(f'Technique: {st.session_state.get("pl_last_technique_v2", "—")}')
        show_generation(st.session_state["pl_last_result_v2"])

# ============================= CLASSIFIER =============================
with classifier_tab:
    st.markdown('<div class="section-title">Airline Tweet Sentiment Classifier</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Enter a customer tweet and let Gemini identify its dominant sentiment.</p>', unsafe_allow_html=True)

    tc_left, tc_right = st.columns([1.2, 0.8], gap="large")
    with tc_left:
        tweet = st.text_area(
            "Paste an airline tweet",
            placeholder="Example: My flight was delayed again and nobody informed us!",
            height=145,
            key="tc_tweet_v2",
        )
        tc_technique = st.selectbox("Choose classification prompt", TECHNIQUES, key="tc_technique_v2")
        classify_clicked = st.button("🔍 Analyse sentiment", key="tc_analyse_v2", use_container_width=True)
    with tc_right:
        st.markdown("#### Sentiment labels")
        st.markdown("😊 **Positive** — praise, satisfaction or a good experience.")
        st.markdown("😐 **Neutral** — factual, unclear or informational wording.")
        st.markdown("😠 **Negative** — complaint, frustration or dissatisfaction.")
        st.caption("The model predicts the sentiment expressed in the text; it may make mistakes.")

    if classify_clicked:
        if not tweet.strip():
            st.warning("Please enter a tweet. Empty or whitespace-only input cannot be classified.")
        elif len(tweet) > 5000:
            st.warning("Tweet is too long. Please keep the input under 5,000 characters.")
        else:
            try:
                classification_prompt = build_prompt(tweet.strip(), tc_technique)
                with st.spinner("Analysing tweet..."):
                    result = run_gemini(classification_prompt, 0.0, 1.0, None, 100)
                st.session_state["tc_last_result_v2"] = result
                st.session_state["tc_last_tweet_v2"] = tweet.strip()
                st.session_state["tc_last_technique_v2"] = tc_technique
            except Exception as e:
                st.error(f"Classification failed: {e}")

    if st.session_state.get("tc_last_result_v2"):
        result = st.session_state["tc_last_result_v2"]
        st.markdown("---")
        show_generation(result, show_label=True)
        with st.expander("🧾 View classification prompt and input"):
            st.markdown("**Input tweet**")
            st.write(st.session_state.get("tc_last_tweet_v2", ""))
            st.markdown("**Prompt sent to Gemini**")
            st.code(build_prompt(
                st.session_state.get("tc_last_tweet_v2", ""),
                st.session_state.get("tc_last_technique_v2", "Zero-shot"),
            ))
        st.markdown("#### Rate this result")
        with st.form("tc_feedback_form_v2"):
            fb_rating = st.select_slider("How useful was this result?", options=[1, 2, 3, 4, 5], value=4,
                                         key="tc_rating_v2")
            fb_source = st.selectbox("Rater", ["Self", "Classmate 1", "Classmate 2", "Other"],
                                     key="tc_source_v2")
            fb_comment = st.text_input("Comment (optional)", placeholder="What worked well or could improve?",
                                       key="tc_comment_v2")
            feedback_submit = st.form_submit_button("💜 Submit rating")
        if feedback_submit:
            try:
                save_feedback(st.session_state.get("tc_last_technique_v2", "Zero-shot"),
                              fb_rating, fb_comment, fb_source)
                st.success("Thank you! Your rating has been saved to feedback.csv.")
            except Exception as e:
                st.error(f"Could not save feedback: {e}")

# ============================= DASHBOARD =============================
with dashboard_tab:
    st.markdown('<div class="section-title">Feedback & Performance Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">A live view of ratings collected from the Prompt Lab.</p>', unsafe_allow_html=True)
    feedback = load_feedback()
    if feedback.empty:
        st.info("No ratings yet. Use the Tweet Classifier tab to submit feedback. Your dashboard will update automatically.")
    else:
        feedback["rating"] = pd.to_numeric(feedback["rating"], errors="coerce")
        feedback = feedback.dropna(subset=["rating"])
        total = len(feedback)
        avg = feedback["rating"].mean() if total else 0
        positive = (feedback["rating"] >= 4).mean() * 100 if total else 0
        people = feedback["source"].nunique()
        m1, m2, m3, m4 = st.columns(4)
        with m1: metric_card("Total ratings", total)
        with m2: metric_card("Average rating", f"{avg:.2f} / 5")
        with m3: metric_card("Positive rate", f"{positive:.1f}%")
        with m4: metric_card("Rater types", people)

        st.markdown("### Technique-wise feedback")
        summary = (feedback.groupby("technique")
                   .agg(ratings=("rating", "count"),
                        average_rating=("rating", "mean"),
                        positive_rate=("rating", lambda x: (x >= 4).mean() * 100))
                   .reset_index()
                   .sort_values("average_rating", ascending=False))
        st.dataframe(
            summary.style.format({"average_rating": "{:.2f}", "positive_rate": "{:.1f}%"}),
            use_container_width=True, hide_index=True
        )
        chart_data = summary.set_index("technique")[["positive_rate"]]
        st.bar_chart(chart_data, y="positive_rate", use_container_width=True)
        lowest = summary.sort_values("average_rating").iloc[0]
        st.warning(f'Lowest-rated technique: **{lowest["technique"]}** '
                   f'({lowest["average_rating"]:.2f}/5). Review its prompt and test an improved version.')
        st.markdown("### Recent feedback")
        st.dataframe(feedback.sort_values("timestamp", ascending=False).head(20),
                     use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Download feedback CSV",
            data=feedback.to_csv(index=False).encode("utf-8"),
            file_name="feedback.csv",
            mime="text/csv",
            key="dashboard_download_v2",
        )

# ============================= ABOUT =============================
with about_tab:
    st.markdown('<div class="section-title">About this project</div>', unsafe_allow_html=True)
    st.markdown(
        """
        This **Generative AI — PR 1: Prompt Lab** demonstrates how prompting techniques
        and generation parameters affect model responses, with a small feedback loop
        for collecting user ratings.

        **Project modules**
        - **Playground:** experiment with prompting techniques, temperature, top-P, top-K and output length.
        - **Tweet Classifier:** classify airline feedback as positive, neutral or negative.
        - **Feedback Dashboard:** review ratings, compare positive-rating rates and export feedback.
        - **About:** project purpose and implementation details.
        """
    )
    st.markdown("### Technology stack")
    a, b, c, d = st.columns(4)
    with a: metric_card("Language", "Python")
    with b: metric_card("Interface", "Streamlit")
    with c: metric_card("LLM", "Gemini")
    with d: metric_card("Storage", "CSV")
    st.markdown("### Important notes")
    st.info(
        "The airline sentiment experiment uses a held-out sample of 30 tweets in the notebook. "
        "One tweet represents about 3.3 percentage points, so small score differences should not "
        "be treated as strong evidence. Collect at least 15 genuine ratings, including two classmates, "
        "and record the actual prompt improvement before submitting."
    )
    st.caption("API credentials are loaded by llm_utils from your local .env file. Do not commit .env to GitHub.")

st.markdown('<div class="footer">GEN AI · PROMPT LAB · PRACTICAL RESEARCH 01</div>', unsafe_allow_html=True)
