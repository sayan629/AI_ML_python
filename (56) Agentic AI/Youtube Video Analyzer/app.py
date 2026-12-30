import re

import streamlit as st

st.set_page_config(page_title="YouTube Video Analyzer", page_icon="🎬", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=DM+Sans:wght@400;500;700&display=swap');

.stApp, .stApp p, .stApp li, .stApp input { font-family: 'DM Sans', sans-serif; }
.stApp h1, .stApp h2, .stApp h3 { font-family: 'Bricolage Grotesque', sans-serif; letter-spacing: -0.02em; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 760px; padding-top: 4rem; }

.hero h1 { font-size: clamp(2.2rem, 7vw, 3.4rem); line-height: 1.05; margin: 0; padding: 0; }
.hero p { color: #5B6478; font-size: 1.1rem; margin: .8rem 0 1.4rem; }

/* video player scrubber */
.scrubber { position: relative; height: 6px; border-radius: 6px; margin-bottom: 2rem;
            background: linear-gradient(90deg, #E5232E 38%, #DCE1EC 38%); }
.scrubber::after { content: ""; position: absolute; left: 38%; top: -5px; width: 16px; height: 16px;
                   margin-left: -8px; border-radius: 50%; background: #E5232E; }

[data-testid="stForm"] { background: #FFF; border: 1px solid #E3E7F0; border-radius: 18px;
                         padding: 1.4rem; box-shadow: 0 12px 32px rgba(20,27,45,.07); }
[data-testid="stFormSubmitButton"] button { width: 100%; border-radius: 10px; padding: .7rem; }
[data-testid="stVideo"] { border-radius: 16px; overflow: hidden; }
</style>

<div class="hero">
  <h1>AI YouTube Video Analyzer</h1>
  <p>Paste a video link and get a clear analysis report.</p>
</div>
<div class="scrubber"></div>
""", unsafe_allow_html=True)


@st.cache_resource
def get_agent():
    from youtube_analyzer import build_youtube_agent
    return build_youtube_agent()


YOUTUBE_PATTERN = re.compile(
    r"^(https?://)?(www\.|m\.)?(youtube\.com/(watch\?|shorts/|live/)|youtu\.be/)\S+$"
)

with st.form("analyze_form"):
    video_url = st.text_input("YouTube video link", placeholder="https://www.youtube.com/watch?v=...")
    submitted = st.form_submit_button("Analyze video", type="primary")

if submitted:
    st.session_state.pop("report", None)
    st.session_state.pop("url", None)
    url = video_url.strip()

    if not url:
        st.warning("Please enter a YouTube video link.")
    elif not YOUTUBE_PATTERN.match(url):
        st.warning("That doesn't look like a YouTube video link. Check it and try again.")
    else:
        if not url.startswith("http"):
            url = "https://" + url
        st.session_state.url = url
        with st.spinner("Analyzing video..."):
            try:
                response = get_agent().run(f"Analyze this video : {url}")
                st.session_state.report = response.content or "No analysis generated."
            except Exception as e:
                st.error(f"Analysis failed: {e}")

if "url" in st.session_state:
    st.video(st.session_state.url)

if "report" in st.session_state:
    with st.container(border=True):
        st.subheader("Analysis report")
        st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        st.session_state.report,
        file_name="video_analysis.md",
        mime="text/markdown",
    )
