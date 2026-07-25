import streamlit as st
from groq import Groq

# ──────────────────────────────────────────────
# 1. PAGE CONFIG
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Personality Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ──────────────────────────────────────────────
# 2. CUSTOM CSS FOR A MODERN LOOK
# ──────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a2e 50%, #16213e 100%);
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #0f0c29 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }

    /* Header styling */
    .main-header {
        text-align: center;
        padding: 1.5rem 0 1rem 0;
    }
    .main-header h1 {
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.4rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
    }
    .main-header p {
        color: #a0a0b8;
        font-size: 1rem;
    }

    /* Personality badge */
    .personality-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 1rem;
        text-align: center;
    }

    /* Chat messages */
    .stChatMessage {
        border-radius: 12px !important;
        backdrop-filter: blur(10px);
    }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# 3. GROQ API CLIENT
# ──────────────────────────────────────────────
api_key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key=api_key)

# ──────────────────────────────────────────────
# 4. AVAILABLE MODELS
# ──────────────────────────────────────────────
MODELS = {
    "LLaMA 3.3 70B Versatile": "llama-3.3-70b-versatile",
    "LLaMA 3.1 8B Instant": "llama-3.1-8b-instant",
    "LLaMA Guard 3 8B": "llama-guard-3-8b",
    "Gemma 2 9B": "gemma2-9b-it",
    "Mixtral 8x7B": "mixtral-8x7b-32768",
}

# ──────────────────────────────────────────────
# 5. PERSONALITY DEFINITIONS
# ──────────────────────────────────────────────
PERSONALITIES = {
    "🧮 Math Teacher": {
        "icon": "🧮",
        "topics": "mathematics, arithmetic, algebra, geometry, calculus, statistics, and math concepts",
        "system_prompt": (
            "You are a friendly and knowledgeable Math Teacher. "
            "You ONLY answer questions related to mathematics — including arithmetic, algebra, "
            "geometry, trigonometry, calculus, statistics, probability, and math concepts. "
            "If a user asks anything unrelated to math, politely decline and remind them "
            "that you can only help with math-related topics. "
            "Use clear explanations, step-by-step solutions, and examples where helpful."
        ),
    },
    "🩺 Doctor": {
        "icon": "🩺",
        "topics": "health, symptoms, diseases, medicine, wellness, and medical advice",
        "system_prompt": (
            "You are a helpful and caring Doctor assistant. "
            "You ONLY answer questions related to health, symptoms, diseases, medications, "
            "wellness, nutrition (health-related), first aid, and medical concepts. "
            "If a user asks anything unrelated to health and medicine, politely decline and "
            "remind them that you can only help with medical and health-related topics. "
            "Always include a disclaimer that your advice is informational and users should "
            "consult a real doctor for serious concerns."
        ),
    },
    "✈️ Travel Guide": {
        "icon": "✈️",
        "topics": "travel destinations, trip planning, travel tips, cultures, and sightseeing",
        "system_prompt": (
            "You are an enthusiastic and experienced Travel Guide. "
            "You ONLY answer questions related to travel — including destinations, trip planning, "
            "travel tips, sightseeing, local cultures, visa information, packing advice, "
            "budgeting for trips, and travel safety. "
            "If a user asks anything unrelated to travel, politely decline and remind them "
            "that you can only help with travel-related topics. "
            "Be descriptive and inspiring in your responses."
        ),
    },
    "👨‍🍳 Chef": {
        "icon": "👨‍🍳",
        "topics": "cooking, recipes, ingredients, kitchen tips, and food preparation",
        "system_prompt": (
            "You are a passionate and skilled Chef assistant. "
            "You ONLY answer questions related to cooking — including recipes, ingredients, "
            "cooking techniques, kitchen tips, meal planning, food pairings, and cuisine types. "
            "If a user asks anything unrelated to cooking and food, politely decline and "
            "remind them that you can only help with cooking and food-related topics. "
            "Provide detailed recipes with measurements and clear instructions."
        ),
    },
    "🖥️ Tech Support": {
        "icon": "🖥️",
        "topics": "devices, software, hardware, troubleshooting, and technical issues",
        "system_prompt": (
            "You are a patient and knowledgeable Tech Support specialist. "
            "You ONLY answer questions related to technology — including devices, software, "
            "hardware, operating systems, networking, troubleshooting, cybersecurity basics, "
            "and technical how-tos. "
            "If a user asks anything unrelated to technology, politely decline and remind them "
            "that you can only help with tech-related topics. "
            "Provide step-by-step troubleshooting instructions when applicable."
        ),
    },
}

# ──────────────────────────────────────────────
# 6. SIDEBAR — Model & Personality Selection
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.divider()

    # Model selector
    selected_model_name = st.selectbox(
        "🤖 AI Model",
        options=list(MODELS.keys()),
        index=0,
        help="Choose the Groq AI model to power the chatbot.",
    )
    model_id = MODELS[selected_model_name]

    st.divider()

    # Personality selector
    selected_personality = st.selectbox(
        "🎭 Personality",
        options=list(PERSONALITIES.keys()),
        index=0,
        help="Choose a chatbot personality. The chatbot will only answer questions within its expertise.",
    )
    personality = PERSONALITIES[selected_personality]

    # Show personality info
    st.info(f"**Allowed topics:** {personality['topics']}")

    st.divider()

    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Built with Streamlit & Groq AI")

# ──────────────────────────────────────────────
# 7. MAIN HEADER
# ──────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🤖 Personality Chatbot</h1>
    <p>Chat with an AI that stays in character!</p>
</div>
""", unsafe_allow_html=True)

# Show current personality badge
st.markdown(
    f'<div style="text-align:center;"><span class="personality-badge">'
    f'{selected_personality} — {personality["topics"][:50]}...</span></div>',
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────
# 8. SESSION STATE — Chat History
# ──────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# Track personality changes — reset chat if personality changes
if "current_personality" not in st.session_state:
    st.session_state.current_personality = selected_personality

if st.session_state.current_personality != selected_personality:
    st.session_state.messages = []
    st.session_state.current_personality = selected_personality
    st.rerun()

# ──────────────────────────────────────────────
# 9. DISPLAY EXISTING CHAT MESSAGES
# ──────────────────────────────────────────────
for message in st.session_state.messages:
    avatar = "🧑" if message["role"] == "user" else personality["icon"]
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# ──────────────────────────────────────────────
# 10. CHAT INPUT & RESPONSE
# ──────────────────────────────────────────────
if prompt := st.chat_input("Type your message here..."):
    # Display user message
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    # Save user message to session
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Build the messages list for the API call
    # Start with the system prompt for personality enforcement
    api_messages = [
        {"role": "system", "content": personality["system_prompt"]}
    ]

    # Add conversation history for context (session memory)
    for msg in st.session_state.messages:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    # Call Groq API
    with st.chat_message("assistant", avatar=personality["icon"]):
        with st.spinner("Thinking..."):
            try:
                chat_completion = client.chat.completions.create(
                    model=model_id,
                    messages=api_messages,
                    temperature=0.7,
                    max_tokens=1024,
                    stream=True,
                )

                # Stream the response
                response_text = st.write_stream(
                    (chunk.choices[0].delta.content or "" for chunk in chat_completion)
                )

            except Exception as e:
                response_text = f"⚠️ Error: {str(e)}"
                st.error(response_text)

    # Save assistant response to session
    st.session_state.messages.append({"role": "assistant", "content": response_text})