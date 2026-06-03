import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Gemini Chat",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS for ChatGPT-like styling
st.markdown("""
<style>
    .stApp {
        background-color: #343541;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 8px;
    }
    .stTextInput > div > div > input {
        background-color: #40414f;
        color: white;
        border: 1px solid #565869;
    }
    .sidebar .sidebar-content {
        background-color: #202123;
    }
    h1, h2, h3 {
        color: white;
    }
    .stMarkdown {
        color: #ececf1;
    }
</style>
""", unsafe_allow_html=True)

# Available Gemini models (Free Tier)
AVAILABLE_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
    "gemini-1.5-flash",
]

# Sidebar configuration
with st.sidebar:
    st.title("⚙️ Configuration")
    st.markdown("---")
    
    # API Key input
    api_key = st.text_input(
        "🔑 Google API Key",
        type="password",
        value=os.getenv("GOOGLE_API_KEY", ""),
        help="Enter your Google Gemini API key. Get one at https://aistudio.google.com/apikey"
    )
    
    st.markdown("---")
    
    # Model selection
    selected_model = st.selectbox(
        "🧠 Select Model",
        options=AVAILABLE_MODELS,
        index=0,
        help="Choose the Gemini model to use for responses"
    )
    
    st.markdown("---")
    
    # Max output tokens
    max_tokens = st.slider(
        "📏 Max Output Tokens",
        min_value=100,
        max_value=8192,
        value=2048,
        step=100,
        help="Maximum number of tokens in the response"
    )
    
    st.markdown("---")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_session = None
        st.rerun()
    
    st.markdown("---")
    st.markdown(
        "💡 **Tip:** Get your API key from\n"
        "[Google AI Studio](https://aistudio.google.com/apikey)"
    )

# Main chat area
st.title("🤖 Gemini Chat")
st.caption(f"Currently using: **{selected_model}**")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_session" not in st.session_state:
    st.session_state.chat_session = None

if "current_model" not in st.session_state:
    st.session_state.current_model = selected_model

# Reset chat session if model changes
if st.session_state.current_model != selected_model:
    st.session_state.current_model = selected_model
    st.session_state.chat_session = None
    st.session_state.messages = []
    st.rerun()


def initialize_chat():
    """Initialize or reinitialize the Gemini chat session."""
    if not api_key or api_key == "your_google_api_key_here":
        return None
    
    try:
        genai.configure(api_key=api_key)
        
        generation_config = genai.types.GenerationConfig(
            max_output_tokens=max_tokens,
        )
        
        model = genai.GenerativeModel(
            model_name=selected_model,
            generation_config=generation_config,
        )
        
        # Convert existing messages to Gemini format for chat history
        history = []
        for msg in st.session_state.messages:
            role = "user" if msg["role"] == "user" else "model"
            history.append({"role": role, "parts": [msg["content"]]})
        
        chat = model.start_chat(history=history)
        return chat
    except Exception as e:
        st.error(f"Error initializing model: {str(e)}")
        return None


# Display chat messages
for message in st.session_state.messages:
    avatar = "👤" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Check for API key
    if not api_key or api_key == "your_google_api_key_here":
        st.error("⚠️ Please enter your Google API Key in the sidebar to start chatting.")
    else:
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        
        # Get response from Gemini
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Thinking..."):
                try:
                    # Initialize chat session
                    chat = initialize_chat()
                    
                    if chat is None:
                        st.error("Failed to initialize chat. Please check your API key.")
                    else:
                        # Remove the last user message from history since we're sending it now
                        if st.session_state.messages:
                            last_msg = st.session_state.messages.pop()
                            chat = initialize_chat()
                            st.session_state.messages.append(last_msg)
                        
                        # Send message and get response
                        response = chat.send_message(prompt)
                        assistant_response = response.text
                        
                        # Display response
                        st.markdown(assistant_response)
                        
                        # Add assistant response to session state
                        st.session_state.messages.append(
                            {"role": "assistant", "content": assistant_response}
                        )
                
                except Exception as e:
                    error_msg = f"❌ Error: {str(e)}"
                    st.error(error_msg)
                    # Remove the user message if we got an error
                    if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                        st.session_state.messages.pop()

# Welcome message when no messages
if not st.session_state.messages:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; color: #8e8ea0;">
        <h3>Welcome to Gemini Chat! 👋</h3>
        <p>Start a conversation by typing a message below.</p>
        <p>You can change the model, temperature, and other settings in the sidebar.</p>
    </div>
    """, unsafe_allow_html=True)
