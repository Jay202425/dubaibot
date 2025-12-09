#!/usr/bin/env python3
"""
Mistral AI Bot - Interactive question answering bot
Answers questions until the user types 'exit'
"""

import os
from mistralai import Mistral

# Initialize the Mistral client with API key
api_key = os.getenv("MISTRAL_API_KEY")
if not api_key:
    print("Error: MISTRAL_API_KEY environment variable is not set")
    exit(1)

client = Mistral(api_key=api_key)

# Conversation history to maintain context
conversation_history = []

def chat_with_bot(user_message: str) -> str:
    """Send a message to Mistral and get a response"""
    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Call Mistral API (using faster model)
    response = client.chat.complete(
        model="mistral-small-latest",
        messages=conversation_history
    )
    
    # Extract assistant response
    assistant_message = response.choices[0].message.content
    
    # Add assistant response to history
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message

def main():
    """Main function to run the bot"""
    print("=" * 60)
    print("Welcome to Mistral AI Bot!")
    print("=" * 60)
    print("Ask me anything. Type 'exit' to quit.\n")
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Check for exit command
            if user_input.lower() == "exit":
                print("\nGoodbye! Thanks for chatting with me.")
                break
            
            # Skip empty inputs
            if not user_input:
                continue
            
            # Get response from bot
            print("\nBot: ", end="", flush=True)
            print("(thinking...)", end=" ", flush=True)
            response = chat_with_bot(user_input)
            print("\r" + " " * 20 + "\r", end="", flush=True)  # Clear loading text
            print("Bot: " + response)
            print()
            
        except KeyboardInterrupt:
            print("\n\nGoodbye! Thanks for chatting with me.")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again.\n")

if __name__ == "__main__":
    main()
