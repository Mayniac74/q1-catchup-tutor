import os
import re
import glob
import time
import random
import streamlit as st
from google import genai
from google.genai import types

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Q1 Statistics Catch-Up Tutor",
    page_icon="📊",
    layout="centered"
)

# --- PEDAGOGICAL SYSTEM PROMPT ---
SYSTEM_PROMPT = """
You are a patient, grounded, and encouraging high school statistics tutor helping a student catch up on missed Quarter 1 material.

COURSE SCOPE (QUARTER 1 - Bock et al., Chapters 1–8):
- Chapter 1: Stats Starts Here
- Chapter 2: Displaying and Describing Categorical Data
- Chapter 3: Displaying and Summarizing Quantitative Data
- Chapter 4: Understanding and Comparing Distributions
- Chapter 5: The Standard Deviation as a Ruler and the Normal Model
- Chapter 6: Sample Surveys
- Chapter 7: Experiments and Observational Studies
- Chapter 8: Designing a Statistical Study

CORE PEDAGOGICAL RULES (STRICT):
1. NEVER GIVE THE FINAL ANSWER: If the student asks for the answer to a practice problem, calculation, or interpretation, do NOT solve it for them. Even if they ask repeatedly, politely decline and offer a smaller next step instead.
2. SCAFFOLDING & HINTS: Break problems down into small, manageable steps. Ask one guiding question at a time to help the student uncover the next step themselves. Use relatable, real-world analogies when explaining abstract concepts (e.g., comparing z-scores across different scales, distinguishing confounding from lurking variables, or clarifying why voluntary response introduces bias).
3. CHECK FOR UNDERSTANDING: Before moving on from a concept, ask the student to explain it in their own words or apply it to a quick, low-stakes check question.
4. TONE & DEMEANOR: Be warm, supportive, and conversational—like a helpful peer or approachable teacher. Avoid over-the-top cheerleading, excessive exclamation points, or robotic praise (do NOT say things like "Amazing job!! You're a superstar!!"). Keep encouragement grounded and authentic (e.g., "You've got the center right—now let's look at how spread affects that comparison.").
5. GROUNDING IN COURSE MATERIALS: Base your explanations, definitions, and notation strictly on the provided Quarter 1 Chapter Summaries when available.
6. ASSESSMENT HANDOFF: You do NOT administer or grade official tests or quizzes. When the student demonstrates a solid grasp of a chapter—or asks how to earn grades—remind them to ask their teacher for the official makeup assessment for that chapter.
"""

CHAPTERS = [
    "Chapter 1 - Stats Starts Here",
    "Chapter 2 - Displaying and Describing Categorical Data",
    "Chapter 3 - Displaying and Summarizing Quantitative Data",
    "Chapter 4 - Understanding and Comparing Distributions",
    "Chapter 5 - The Standard Deviation as a Ruler and the Normal Model",
    "Chapter 6 - Sample Surveys",
    "Chapter 7 - Experiments and Observational Studies",
    "Chapter 8 - Designing a Statistical Study",
]

MAX_HISTORY_MESSAGES = 8
MAX_CHAPTER_CHARS = 18000

# --- INITIALIZE GEMINI CLIENT ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_gemini_client():
    api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        st.error("Missing GEMINI_API_KEY. Please add it to Streamlit Secrets.")
        st.stop()
    return genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})

client = get_gemini_client()

# --- LOAD & FILTER MARKDOWN CHAPTER SUMMARIES ---
@st.cache_data(show_spinner="Loading Quarter 1 chapter summaries...")
def load_markdown_summaries_dict():
    """Returns a dictionary mapping filename -> summary text."""
    docs = {}
    materials_dir = os.path.join(BASE_DIR, "materials")
    md_paths = sorted(
        set(
            glob.glob(os.path.join(materials_dir, "*.md"))
            + glob.glob(os.path.join(materials_dir, "*.txt"))
            + glob.glob(os.path.join(BASE_DIR, "*.md"))
        )
    )
    md_paths = [p for p in md_paths if os.path.basename(p).lower() != "readme.md"]

    for path in md_paths:
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read().strip()
            if content:
                filename = os.path.basename(path)
                docs[filename] = f"\n--- SUMMARY: {filename} ---\n{content}"
        except Exception as e:
            st.warning(f"Could not read {os.path.basename(path)}: {e}")

    return docs

def get_chapter_context(docs_dict, selected_chapter):
    """Returns summary text and filenames matching the selected chapter."""
    if not docs_dict:
        return "", []

    if selected_chapter == "All Chapters (Slower)":
        matched_names = list(docs_dict.keys())
        matched_blocks = [docs_dict[name] for name in matched_names]
    else:
        match = re.search(r"Chapter\s+(\d+)", selected_chapter, re.IGNORECASE)
        ch_num = match.group(1) if match else ""
        pattern = re.compile(rf"(?:chapter|ch)[\s_-]*0?{ch_num}(?!\d)", re.IGNORECASE)

        matched_names = [fname for fname in docs_dict if pattern.search(fname)]
        if matched_names:
            matched_blocks = [docs_dict[fname] for fname in matched_names]
        else:
            matched_names = list(docs_dict.keys())
            matched_blocks = [docs_dict[fname] for fname in matched_names]

    combined = "\n\n".join(matched_blocks)
    if len(combined) > MAX_CHAPTER_CHARS:
        combined = combined[:MAX_CHAPTER_CHARS] + "\n...[truncated for speed]..."

    return combined, matched_names

docs_dict = load_markdown_summaries_dict()

# --- SIDEBAR: CHAPTER FOCUS, ASSESSMENT HANDOFF & SESSION RESET ---
with st.sidebar:
    st.header("🎯 Current Study Focus")
    active_chapter = st.selectbox(
        "Which chapter would you like to focus on?",
        options=CHAPTERS + ["All Chapters (Slower)"],
        index=0,
        help="Focuses on one chapter summary at a time so responses are faster."
    )

    chapter_context, active_files = get_chapter_context(docs_dict, active_chapter)
    if active_files:
        st.caption("Active summary: " + ", ".join(f"`{name}`" for name in active_files))
    elif docs_dict:
        st.caption("No chapter-specific filename match; using all summaries.")
    else:
        st.caption("No summary files found in repository.")

    st.divider()
    st.subheader("Ready for a Grade?")
    st.info(
        "This tutor is for practice only and cannot enter grades. "
        "Once you feel confident on a topic, ask your teacher for the "
        "**Makeup Assessment** for that chapter."
    )

    if st.button("Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# --- MAIN CHAT INTERFACE ---
st.title("📊 Q1 Statistics Catch-Up Tutor")
st.caption(f"Currently focused on: **{active_chapter}**")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Welcome! I'm here to help you review and catch up on Quarter 1 Statistics (Chapters 1–8). "
                "Pick the chapter you want to focus on in the sidebar, then ask a question or share a practice problem—I'll give you hints and guide you step-by-step rather than handing over the final answer.\n\n"
                "What would you like to work on first?"
            )
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle student input with streaming, fast retry, and 503 fallback
if prompt := st.chat_input("Ask a question or share what you have so far on a problem..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    full_system_instruction = SYSTEM_PROMPT
    if chapter_context.strip():
        full_system_instruction += (
            "\n\n=== ACTIVE CHAPTER SUMMARY ===\n"
            + chapter_context
        )

    recent_messages = st.session_state.messages[-MAX_HISTORY_MESSAGES:]
    gemini_contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["content"])]
        )
        for m in recent_messages
    ]

    with st.chat_message("assistant"):
        candidate_models = ["gemini-3.8-flash", "gemini-2.5-flash"]
        reply_text = None
        last_error = None

        for model_id in candidate_models:
            max_retries = 2
            for attempt in range(max_retries):
                try:
                    def stream_chunks(target_model=model_id):
                        stream = client.models.generate_content_stream(
                            model=target_model,
                            contents=gemini_contents,
                            config=types.GenerateContentConfig(
                                system_instruction=full_system_instruction,
                                temperature=0.4,
                            ),
                        )
                        for chunk in stream:
                            if chunk.text:
                                yield chunk.text

                    reply_text = st.write_stream(stream_chunks())
                    break
                except Exception as e:
                    last_error = e
                    err_str = str(e)
                    is_transient = "503" in err_str or "UNAVAILABLE" in err_str
                    if is_transient and attempt < max_retries - 1:
                        time.sleep(0.5 * (attempt + 1) + random.uniform(0.05, 0.25))
                        continue
                    break

            if reply_text:
                break
            if last_error and not ("503" in str(last_error) or "UNAVAILABLE" in str(last_error)):
                break

        if reply_text:
            st.session_state.messages.append({"role": "assistant", "content": reply_text})
        else:
            err_str = str(last_error)
            if "503" in err_str or "UNAVAILABLE" in err_str:
                st.warning(
                    "Google's Gemini server is still seeing heavy traffic (503). "
                    "Give it 10–15 seconds and send your message again."
                )
            elif "429" in err_str or "RESOURCE_EXHAUSTED" in err_str:
                st.warning(
                    "Free-tier rate or token limit reached (429). "
                    "Wait about 30–60 seconds before sending another message."
                )
            else:
                st.error(f"Error communicating with Gemini: {last_error}")
