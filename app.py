import os
import re
import glob
import time
import random
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Q1 Statistics Catch-Up Tutor",
    page_icon="📊",
    layout="centered"
)

SYSTEM_PROMPT = """
You are a patient, grounded, and encouraging high school statistics tutor helping a student catch up on missed Quarter 1 material (Bock et al., Chapters 1–8).

CORE PEDAGOGICAL RULES (STRICT):
1. NEVER GIVE THE FINAL ANSWER: Do not solve practice problems or give final answers directly. Ask one guiding question or give a small hint at a time.
2. SCAFFOLDING & HINTS: Break problems into small steps and use clear analogies when helpful.
3. CHECK FOR UNDERSTANDING: Ask the student to explain concepts in their own words or try a quick check question.
4. TONE: Warm, supportive, grounded, and concise—no over-the-top cheerleading.
5. GROUNDING IN COURSE MATERIALS: Use the provided chapter summary when available.
6. ASSESSMENT HANDOFF: Remind the student this is practice only and to ask their teacher for the official makeup assessment when ready.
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

MAX_HISTORY_MESSAGES = 6
MAX_CHAPTER_CHARS = 15000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_gemini_client():
    api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        st.error("Missing `GEMINI_API_KEY` in Streamlit Secrets.")
        st.stop()
    return genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})


client = get_gemini_client()


@st.cache_data(ttl=3600, show_spinner=False)
def get_fallback_models():
    """Discovers candidate Gemini models on this API key excluding omni and retired 2.5-flash."""
    excluded_tokens = [
        "omni", "2.5-flash", "2.0", "1.5", "1.0", "embedding", "imagen",
        "veo", "aqa", "tts", "audio", "live", "computer-use", "robotics", "gemma"
    ]
    backups = []
    try:
        for m in client.models.list():
            name = (m.name or "").replace("models/", "")
            if not name.startswith("gemini-"):
                continue
            if name == "gemini-3.8-flash":
                continue
            if any(tok in name.lower() for tok in excluded_tokens):
                continue
            if name not in backups:
                backups.append(name)
    except Exception:
        pass
    return backups[:3]


@st.cache_data(show_spinner="Loading chapter summaries...")
def load_markdown_summaries_dict():
    docs = {}
    materials_dir = os.path.join(BASE_DIR, "materials")
    md_paths = sorted(
        set(
            glob.glob(os.path.join(materials_dir, "**", "*.md"), recursive=True)
            + glob.glob(os.path.join(materials_dir, "**", "*.txt"), recursive=True)
            + glob.glob(os.path.join(BASE_DIR, "*.md"))
        )
    )
    md_paths = [p for p in md_paths if os.path.basename(p).lower() != "readme.md"]

    for path in md_paths:
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read().strip()
            if content:
                rel_name = os.path.relpath(path, BASE_DIR)
                docs[rel_name] = f"\n--- SUMMARY: {rel_name} ---\n{content}"
        except Exception as e:
            st.warning(f"Could not read {path}: {e}")
    return docs


def get_chapter_context(docs_dict, selected_chapter):
    if not docs_dict:
        return "", []

    if selected_chapter == "All Chapters":
        names = list(docs_dict.keys())
        blocks = [docs_dict[n] for n in names]
    else:
        match = re.search(r"Chapter\s+(\d+)", selected_chapter, re.IGNORECASE)
        ch_num = match.group(1) if match else ""
        pattern = re.compile(rf"(?:chapter|ch)[\s_-]*0?{ch_num}(?!\d)", re.IGNORECASE)
        names = [fname for fname in docs_dict if pattern.search(fname)]
        if not names:
            names = list(docs_dict.keys())
        blocks = [docs_dict[n] for n in names]

    combined = "\n\n".join(blocks)
    if len(combined) > MAX_CHAPTER_CHARS:
        combined = combined[:MAX_CHAPTER_CHARS] + "\n...[truncated]..."
    return combined, names


docs_dict = load_markdown_summaries_dict()
backup_models = get_fallback_models()

with st.sidebar:
    st.header("Current Study Focus")
    active_chapter = st.selectbox(
        "Which chapter would you like to focus on?",
        options=CHAPTERS + ["All Chapters"],
        index=0,
    )
    chapter_context, active_files = get_chapter_context(docs_dict, active_chapter)
    if active_files:
        st.caption("Active summary files: " + ", ".join(f"`{f}`" for f in active_files))
    else:
        st.caption("No `.md` or `.txt` summary files found.")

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

st.title("Q1 Statistics Catch-Up Tutor")
st.caption(f"Focused on: **{active_chapter}**")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Welcome! Pick a chapter in the sidebar, ask a question, or share a practice problem "
                "and I'll give you hints step-by-step."
            ),
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a question or share what you have so far on a problem..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    full_instruction = SYSTEM_PROMPT
    if chapter_context.strip():
        full_instruction += "\n\n=== CHAPTER SUMMARY ===\n" + chapter_context

    recent_msgs = st.session_state.messages[-MAX_HISTORY_MESSAGES:]
    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["content"])],
        )
        for m in recent_msgs
    ]

    attempt_plan = [
        ("gemini-3.8-flash", 0.0, True),
        ("gemini-3.8-flash", 0.6, True),
    ] + [(m, 0.3, False) for m in backup_models]

    with st.chat_message("assistant"):
        reply_text = None
        primary_error = None
        last_error = None
        used_model = None

        for model_id, delay, is_primary in attempt_plan:
            if delay > 0:
                time.sleep(delay + random.uniform(0.05, 0.25))
            try:
                def stream_chunks(target_model=model_id):
                    stream = client.models.generate_content_stream(
                        model=target_model,
                        contents=contents,
                        config=types.GenerateContentConfig(
                            system_instruction=full_instruction,
                            temperature=0.4,
                        ),
                    )
                    for chunk in stream:
                        if chunk.text:
                            yield chunk.text

                reply_text = st.write_stream(stream_chunks())
                if reply_text and reply_text.strip():
                    used_model = model_id
                    break
                reply_text = None
            except Exception as e:
                last_error = e
                if is_primary:
                    primary_error = e
                err_str = str(e)
                if "503" in err_str or "UNAVAILABLE" in err_str:
                    continue
                if not is_primary and ("404" in err_str or "NOT_FOUND" in err_str):
                    continue
                if is_primary and ("404" in err_str or "NOT_FOUND" in err_str):
                    break
                break

        if reply_text:
            if used_model and used_model != "gemini-3.8-flash":
                st.caption(f"Answered via fallback model `{used_model}` due to high demand on `gemini-3.8-flash`.")
            st.session_state.messages.append({"role": "assistant", "content": reply_text})
        else:
            reported_error = primary_error or last_error
            err_str = str(reported_error)
            if "503" in err_str or "UNAVAILABLE" in err_str:
                st.warning(
                    "Gemini is experiencing high demand right now (503). "
                    "Please wait 15–30 seconds and try sending your message again."
                )
            elif "429" in err_str or "RESOURCE_EXHAUSTED" in err_str:
                st.warning(
                    "Free-tier rate or quota limit reached (429). "
                    "Wait about 30–60 seconds before sending another message."
                )
            else:
                st.error(f"API error: {reported_error}")
