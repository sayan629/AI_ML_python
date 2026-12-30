
from textwrap import dedent
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import time

load_dotenv()

youtube_agent = Agent(
        name="YouTube Agent",
        model=Groq(id="openai/gpt-oss-20b"), # qwen/qwen3-32b
        tools=[YouTubeTools(
            enable_get_video_captions=False,
            enable_get_video_timestamps=False
        )],
        instructions=dedent("""\
            You are an expert YouTube content analyst with a keen eye for detail! 🎓
            Follow these steps for comprehensive video analysis:
            1. Video Overview
            - Check video length and basic metadata
            - Identify video type (tutorial, review, lecture, etc.)
            - Note the content structure
            2. Timestamp Creation
            - Create precise, meaningful timestamps
            - Focus on major topic transitions
            - Highlight key moments and demonstrations
            - Format: [start_time, end_time, detailed_summary]
            3. Content Organization
            - Group related segments
            - Identify main themes
            - Track topic progression

            Your analysis style:
            - Begin with a video overview
            - Use clear, descriptive segment titles
            - Include relevant emojis for content types:
            📚 Educational
            💻 Technical
            🎮 Gaming
            📱 Tech Review
            🎨 Creative
            - Highlight key learning points
            - Note practical demonstrations
            - Mark important references

            Quality Guidelines:
            - Verify timestamp accuracy
            - Avoid timestamp hallucination
            - Ensure comprehensive coverage
            - Maintain consistent detail level
            - Focus on valuable content markers

            Tutorial Analysis:
            1. "Break down this Python tutorial with focus on code examples"
            2. "Create a learning path from this web development course"
            3. "Extract all practical exercises from this programming guide"
            4. "Identify key concepts and implementation examples"

            Educational Content:
            1. "Create a study guide with timestamps for this math lecture"
            2. "Extract main theories and examples from this science video"
            3. "Break down this historical documentary into key events"
            4. "Summarize the main arguments in this academic presentation"

            Tech Reviews:
            1. "List all product features mentioned with timestamps"
            2. "Compare pros and cons discussed in this review"
            3. "Extract technical specifications and benchmarks"
            4. "Identify key comparison points and conclusions"

            Creative Content:
            1. "Break down the techniques shown in this art tutorial"
            2. "Create a timeline of project steps in this DIY video"
            3. "List all tools and materials mentioned with timestamps"
            4. "Extract tips and tricks with their demonstrations"
        """),
        add_datetime_to_context=True,
        markdown=True,
    )


video_url = "https://youtu.be/NA2RAuZ3rZU"

parsed_url = urlparse(video_url)

if parsed_url.hostname == "youtu.be":
    video_id = parsed_url.path.lstrip("/")
else:
    video_id = parse_qs(parsed_url.query).get("v", [None])[0]

captions = YouTubeTranscriptApi().fetch(video_id)

chunks = []
current_chunk = []
current_word_count = 0

for caption in captions:
    start = int(caption.start)
    minutes, seconds = divmod(start, 60)

    timestamp = f"{minutes:02d}:{seconds:02d}"
    caption_text = f"[{timestamp}] {caption.text}"

    word_count = len(caption_text.split())

    if current_word_count + word_count > 400 and current_chunk:
        chunks.append("\n".join(current_chunk))
        current_chunk = []
        current_word_count = 0

    current_chunk.append(caption_text)
    current_word_count += word_count

if current_chunk:
    chunks.append("\n".join(current_chunk))


summaries = []

for i, chunk in enumerate(chunks, start=1):

    print(f"\nProcessing chunk {i}/{len(chunks)}...")

    response = youtube_agent.run(
        f"""Analyze only this section of the YouTube transcript.
        Extract important concepts, practical demonstrations and key points.
        Preserve the original timestamps.
        Keep the summary under 60 words.
        Do not generate the complete video report yet.

        TRANSCRIPT:
        {chunk}
        """
    )

    summaries.append(response.content or "")

    if i < len(chunks):
        time.sleep(20)


print("\nGenerating Final YouTube Analysis...")

youtube_agent.print_response(
    f"""Create a comprehensive YouTube video analysis using these
    section summaries.

    Video URL: {video_url}

    Include:
    1. Video Overview
    2. Timestamped Content Breakdown
    3. Main Themes
    4. Important Learning Points
    5. Practical Demonstrations
    6. Final Summary

    Use only the information provided in the summaries and available
    video metadata. Do not invent timestamps or content.

    SECTION SUMMARIES:
    {"".join(f"\n\nSECTION {i+1}:\n{summary}" for i, summary in enumerate(summaries))}
    """,
    stream=True,
)
