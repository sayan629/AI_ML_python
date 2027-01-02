
from textwrap import dedent
import os
import streamlit as st

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools


# Load API key from Streamlit Secrets
GROQ_API_KEY = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY is missing. Configure it in Streamlit Secrets.")
    st.stop()

os.environ["GROQ_API_KEY"] = GROQ_API_KEY


def build_youtube_agent():
    return Agent(
        name="YouTube Agent",
        model=Groq(id="openai/gpt-oss-20b"),
        tools=[YouTubeTools()],
        instructions=dedent("""\
            You are an expert YouTube content analyst with a keen eye for detail!

            Tool Usage Rules:
            - When calling get_youtube_video_captions, only pass the url argument.
            - Do NOT pass a language parameter.

            Follow these steps for comprehensive video analysis:

            1. Video Overview
            - Check video length and basic metadata.
            - Identify video type.
            - Note the content structure.

            2. Timestamp Creation
            - Create precise, meaningful timestamps.
            - Focus on major topic transitions.
            - Highlight key moments and demonstrations.
            - Format: [start_time, end_time, detailed_summary].

            3. Content Organization
            - Group related segments.
            - Identify main themes.
            - Track topic progression.

            Analysis Style:
            - Begin with a video overview.
            - Use clear, descriptive segment titles.
            - Include relevant emojis.
            - Highlight key learning points.
            - Note practical demonstrations.
            - Mark important references.

            Quality Guidelines:
            - Verify timestamp accuracy.
            - Avoid timestamp hallucination.
            - Ensure comprehensive coverage.
            - Maintain consistent detail level.
            - Focus on valuable content markers.
        """),
        add_datetime_to_context=True,
        markdown=True,
    )
