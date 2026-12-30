
import streamlit as st
import torch
from datetime import datetime
from utils.music_generator import load_musicgen, generate_music


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="MelodyAI | AI Music Studio",
    page_icon="🎵",
    layout="wide"
)


# ==================================================
# CUSTOM THEME
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(
        135deg,
        #080D1B,
        #111A35,
        #17102B
    );
    color: #F8FAFC;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Headings */
h1, h2, h3, h4 {
    color: #FFFFFF !important;
}

/* Labels */
.stApp label {
    color: #F8FAFC !important;
    font-weight: 600;
}

/* Text */
.stApp p,
.stApp li {
    color: #E2E8F0;
}

/* Input fields */
div[data-testid="stTextArea"] textarea {
    background-color: #202B49 !important;
    color: #FFFFFF !important;
    border: 2px solid #A78BFA !important;
    border-radius: 10px;
}

/* Select boxes */
div[data-testid="stSelectbox"] > div,
div[data-testid="stMultiSelect"] > div {
    border-radius: 10px;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: linear-gradient(
        90deg,
        #7C3AED,
        #A855F7
    );
    color: #FFFFFF !important;
    font-weight: 800;
    font-size: 16px;
    padding: 12px;
    border-radius: 12px;
    border: 2px solid #C4B5FD;
}

/* Button hover */
.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #9333EA,
        #C084FC
    );
    border: 2px solid #FFFFFF;
}

/* Download button */
div[data-testid="stDownloadButton"] button {
    background: #047857 !important;
    color: #FFFFFF !important;
    font-weight: 800 !important;
    border: 2px solid #34D399 !important;
    border-radius: 10px !important;
    width: 100%;
}

/* Notification text: dark and readable */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #111827 !important;
    font-weight: 800 !important;
}

/* Feature panel */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #A78BFA !important;
    border-radius: 14px;
}

/* Footer */
.footer-text {
    color: #CBD5E1;
    text-align: center;
}

/* Slider labels */
div[data-testid="stSlider"] {
    color: #FFFFFF;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD MODEL
# ==================================================

@st.cache_resource(show_spinner="Loading MusicGen AI model...")
def get_model():
    return load_musicgen()


# ==================================================
# SESSION STATE
# ==================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "generated_audio" not in st.session_state:
    st.session_state.generated_audio = None

if "generation_details" not in st.session_state:
    st.session_state.generation_details = None

if "custom_prompt" not in st.session_state:
    st.session_state.custom_prompt = ""

if "prompt_example" not in st.session_state:
    st.session_state.prompt_example = "Select an example"


# ==================================================
# MOOD OPTIONS
# ==================================================

moods = {
    "Happy": "cheerful, uplifting, joyful and positive music",
    "Sad": "emotional, melancholic and slow music",
    "Calm": "peaceful, relaxing and soothing music",
    "Energetic": "powerful, exciting and energetic music"
}


# ==================================================
# PROMPT EXAMPLES
# ==================================================

prompt_examples = {
    "Sunny Morning":
        "A cheerful melody for a beautiful sunny morning",

    "Relaxing Evening":
        "Peaceful relaxing music for a quiet evening",

    "Cinematic Scene":
        "Emotional cinematic background music",

    "Adventure":
        "Energetic adventurous music with a powerful rhythm",

    "Romantic Melody":
        "Soft romantic instrumental music",

    "Nature Inspired":
        "Calm music inspired by nature and flowing water"
}


# ==================================================
# HEADER
# ==================================================

st.markdown("---")

st.title("🎵 MelodyAI")

st.subheader("Your AI-Powered Music Generation Studio")

st.write(
    "Transform your imagination into beautiful music "
    "using Artificial Intelligence."
)

st.markdown("---")


# ==================================================
# MAIN LAYOUT
# ==================================================

left_col, right_col = st.columns(
    [2, 1],
    gap="large"
)


# ==================================================
# LEFT COLUMN - MUSIC CREATION
# ==================================================

with left_col:

    st.header("🎼 Create Your Music")

    st.write(
        "Customize your music by selecting a mood, "
        "instruments and duration."
    )

    # Mood
    selected_mood = st.selectbox(
        "🎭 Choose Music Mood",
        list(moods.keys())
    )

    # Instruments
    selected_instruments = st.multiselect(
        "🎸 Select Instruments",
        [
            "Piano",
            "Guitar",
            "Drums",
            "Violin",
            "Flute",
            "Synthesizer"
        ],
        default=["Piano", "Guitar"]
    )

    # Duration
    duration = st.slider(
        "⏱️ Music Duration (seconds)",
        min_value=2,
        max_value=10,
        value=5
    )

    # Prompt examples
    st.subheader("💡 Prompt Examples")

    example = st.selectbox(
        "Choose a sample prompt",
        ["Select an example"] + list(prompt_examples.keys()),
        key="prompt_example"
    )

    if st.button("✨ Use Selected Example"):

        if example != "Select an example":
            st.session_state.custom_prompt = prompt_examples[example]
            st.rerun()

        else:
            st.warning("Please select a prompt example first.")

    # Custom prompt
    custom_prompt = st.text_area(
        "✍️ Describe the music you want to generate",
        key="custom_prompt",
        placeholder=(
            "Example: Create peaceful piano music "
            "with a relaxing atmosphere..."
        ),
        height=120
    )

    # Generate button
    generate_button = st.button(
        "✨ Generate AI Music",
        use_container_width=True
    )


# ==================================================
# RIGHT COLUMN - FEATURES
# ==================================================

with right_col:

    with st.container(border=True):

        st.subheader("🌟 Explore MelodyAI")

        st.write("🎹 AI-Powered Music Generation")

        st.write("🎭 Multiple Music Moods")

        st.write("🎸 Custom Instrument Selection")

        st.write("⏱️ Adjustable Music Duration")

        st.write("📥 Download Generated Music")

        st.write("🎧 Listen to Your Creation")

    with st.container(border=True):

        st.subheader("⚙️ Powered By")

        st.write("🎼 Meta MusicGen Small")

        st.write("🔥 PyTorch and Hugging Face")

        st.write("🚀 NVIDIA CUDA")

        st.write("💻 Python and Streamlit")


# ==================================================
# MUSIC GENERATION
# ==================================================

if generate_button:

    if not custom_prompt.strip():

        st.warning("Please enter a music description first.")

    else:

        try:

            # Load model
            with st.spinner("Preparing your AI music studio..."):

                processor, model, device = get_model()

            # Build final prompt
            instrument_text = ", ".join(selected_instruments)

            final_prompt = (
                f"{custom_prompt}. "
                f"The music should be {moods[selected_mood]}. "
                f"Use these instruments: {instrument_text}."
            )

            # Generating notification
            st.info(
                f"🎮 Generating music using {str(device).upper()}"
            )

            # Generate music
            with st.spinner("Creating your music. Please wait..."):

                audio_bytes, sample_rate = generate_music(
                    final_prompt,
                    duration,
                    processor,
                    model,
                    device
                )

            # Save generated audio
            st.session_state.generated_audio = audio_bytes

            # Save details
            st.session_state.generation_details = {
                "mood": selected_mood,
                "instruments": instrument_text,
                "duration": duration,
                "prompt": custom_prompt,
                "sample_rate": sample_rate,
                "device": str(device)
            }

            # Save history
            st.session_state.history.insert(
                0,
                {
                    "prompt": custom_prompt,
                    "mood": selected_mood,
                    "duration": duration,
                    "time": datetime.now().strftime(
                        "%d-%m-%Y %I:%M %p"
                    )
                }
            )

            # Success notification
            st.success(
                "🎉 Your AI-generated music is ready!"
            )

        except torch.cuda.OutOfMemoryError:

            st.error(
                "GPU memory is insufficient. "
                "Please restart the app and try a shorter duration."
            )

        except Exception as e:

            st.error(
                f"Music generation failed: {str(e)}"
            )


# ==================================================
# GENERATED MUSIC OUTPUT
# ==================================================

if st.session_state.generated_audio is not None:

    st.markdown("---")

    st.header("🎧 Your Generated Music")

    # Audio player
    st.audio(
        st.session_state.generated_audio,
        format="audio/wav"
    )

    # Download
    st.download_button(
        label="⬇️ Download Your Music",
        data=st.session_state.generated_audio,
        file_name="MelodyAI_Generated_Music.wav",
        mime="audio/wav",
        use_container_width=True
    )

    # Details
    st.header("📝 Generation Details")

    details = st.session_state.generation_details

    if details:

        col1, col2 = st.columns(2)

        with col1:

            st.write(f"🎭 **Mood:** {details['mood']}")

            st.write(
                f"🎸 **Instruments:** {details['instruments']}"
            )

        with col2:

            st.write(
                f"⏱️ **Duration:** {details['duration']} seconds"
            )

            st.write(
                f"⚙️ **Device:** {details['device']}"
            )

        st.write("✍️ **Music Description:**")

        st.write(details["prompt"])


# ==================================================
# GENERATION HISTORY
# ==================================================

if st.session_state.history:

    st.markdown("---")

    st.header("🕒 Generation History")

    for index, item in enumerate(
        st.session_state.history,
        start=1
    ):

        with st.expander(
            f"🎵 Generation {index} — {item['mood']}"
        ):

            st.write(f"**Prompt:** {item['prompt']}")

            st.write(f"**Mood:** {item['mood']}")

            st.write(
                f"**Duration:** {item['duration']} seconds"
            )

            st.write(
                f"**Generated:** {item['time']}"
            )


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    "<h3 style='text-align:center;color:#C4B5FD;'>"
    "🎵 MelodyAI"
    "</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#CBD5E1;'>"
    "AI-Powered Music Generation Studio"
    "</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#CBD5E1;'>"
    "Built with Python, Streamlit, PyTorch and Meta MusicGen."
    "</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#A78BFA;'>"
    "CodeAlpha Internship Project"
    "</p>",
    unsafe_allow_html=True
)
