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


from urllib.parse import urlparse, parse_qs
from youtube_analyzer import fetch_transcript, analyze_transcript


def get_video_id(url):
    parsed = urlparse(url if "://" in url else "https://" + url)
    host = (parsed.hostname or "").lower()
    parts = parsed.path.strip("/").split("/")
    if host == "youtu.be":
        video_id = parts[0]
    elif host in {"youtube.com", "www.youtube.com", "m.youtube.com"}:
        if parts[0] == "watch":
            video_id = parse_qs(parsed.query).get("v", [""])[0]
        elif len(parts) >= 2 and parts[0] in {"shorts", "live", "embed"}:
            video_id = parts[1]
        else:
            return None
    else:
        return None
    return video_id if re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id) else None


with st.expander("How to copy a YouTube transcript"):
    st.markdown(
        "1. Open the video on YouTube in your browser.\n"
        "2. Expand the video description and select **Show transcript**, if available.\n"
        "3. Select and copy the transcript text.\n"
        "4. Paste it into **Transcript (optional)** below, then select **Analyze video**."
    )
    st.caption("Some videos do not offer a transcript. You can also paste your own transcript.")

with st.form("analyze_form"):
    video_url = st.text_input("YouTube video link", placeholder="https://www.youtube.com/watch?v=...")
    manual = st.text_area("Transcript (optional)", help="Paste a transcript here if YouTube captions are unavailable. Include timestamps if you have them.")
    submitted = st.form_submit_button("Analyze video", type="primary")

if submitted:
    st.session_state.pop("report", None)
    st.session_state.pop("url", None)
    url = video_url.strip()
    video_id = get_video_id(url)
    if not video_id:
        st.warning("Please enter a valid YouTube video link.")
    else:
        st.session_state.url = "https://www.youtube.com/watch?v=" + video_id
        with st.spinner("Analyzing video..."):
            try:
                transcript = manual.strip() or fetch_transcript(video_id)
                if not transcript.strip():
                    raise RuntimeError("The transcript is empty.")
            except Exception as exc:
                if type(exc).__name__ in {"RequestBlocked", "IpBlocked"}:
                    st.warning("YouTube blocked the cloud caption request. Open the video on YouTube, copy its transcript, and paste it into Transcript (optional). Then select Analyze video.")
                else:
                    st.error(f"Could not retrieve captions ({type(exc).__name__}). Check whether the video has a transcript, or paste one into Transcript (optional).")
            else:
                try:
                    progress = st.progress(0.0, text="Preparing analysis")
                    try:
                        st.session_state.report = analyze_transcript(
                            get_agent(), transcript,
                            progress=lambda value, text: progress.progress(value, text=text),
                        )
                    finally:
                        progress.empty()
                except Exception as exc:
                    st.error(f"Analysis failed: {exc}")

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
