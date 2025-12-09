# Mistral AI Bot

An interactive chatbot powered by Mistral AI that answers questions until you type `exit`.

## Features

- **Interactive Chat**: Ask questions and get instant responses from Mistral AI
- **Conversation History**: Maintains context across multiple messages
- **Fast Responses**: Uses the `mistral-small-latest` model for quick replies
- **User-Friendly**: Simple interface with loading indicators

## Prerequisites

- Python 3.8 or higher
- Mistral AI API key

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/mistral-ai-bot.git
cd mistral-ai-bot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install mistralai
```

4. Set your Mistral API key as an environment variable:
```bash
# On Windows (PowerShell)
$env:MISTRAL_API_KEY = "your-api-key-here"

# On macOS/Linux
export MISTRAL_API_KEY="your-api-key-here"
```

## Usage

Run the bot:
```bash
python mistral_bot.py
```

Then start asking questions! Type `exit` to quit.

### Example:
```
Welcome to Mistral AI Bot!
============================================================
Ask me anything. Type 'exit' to quit.

You: What is AI?
Bot: (thinking...)
Bot: AI, or Artificial Intelligence, is the simulation of human intelligence...

You: exit
Goodbye! Thanks for chatting with me.
```

## Configuration

- **Model**: Currently set to `mistral-small-latest` for fast responses
- **API Key**: Set via `MISTRAL_API_KEY` environment variable

## Troubleshooting

- **"MISTRAL_API_KEY environment variable is not set"**: Make sure to set your API key before running the bot
- **Slow responses**: This is normal as it depends on network latency and API server load
- **Connection errors**: Check your internet connection and API key validity

## License

MIT License

## Author

Created with Mistral AI API
