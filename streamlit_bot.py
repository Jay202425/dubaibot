#!/usr/bin/env python3
"""
Mistral AI Bot - Streamlit version
Interactive chatbot powered by Mistral AI
"""

import streamlit as st
import os
from mistralai import Mistral

# Set page config
st.set_page_config(
    page_title="Mistral AI Bot",
    page_icon="🤖",
    layout="wide"
)

# Title and description
st.title("🤖 Mistral AI Bot")
st.markdown("Ask me anything! Powered by Mistral AI")

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# API Key setup
api_key = os.getenv("MISTRAL_API_KEY")

if not api_key:
    st.warning("⚠️ Please set the MISTRAL_API_KEY environment variable")
    st.info("""
    To use this app, you need a Mistral API key:
    1. Get your API key from [Mistral AI](https://console.mistral.ai/)
    2. Set it as an environment variable: `MISTRAL_API_KEY=your-key-here`
    3. Run: `streamlit run streamlit_bot.py`
    """)
else:
    # Initialize Mistral client
    client = Mistral(api_key=api_key)
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me something..."):
        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get response from Mistral
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = client.chat.complete(
                        model="mistral-small-latest",
                        messages=st.session_state.messages
                    )
                    
                    assistant_message = response.choices[0].message.content
                    
                    # Add assistant response to history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": assistant_message
                    })
                    
                    # Display the response
                    st.markdown(assistant_message)
                
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    # Sidebar with options
    with st.sidebar:
        st.header("Options")
        
        if st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
        
        st.divider()
        st.markdown("### About")
        st.markdown("""
        This is a chatbot powered by **Mistral AI**.
        
        - Uses `mistral-small-latest` model
        - Maintains conversation context
        - Fast and responsive
        
        [View on GitHub](https://github.com/Jay202425/dubaibot)
        """)
