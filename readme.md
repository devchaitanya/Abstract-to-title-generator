# Abstract-to-Title Discord Bot

This repository provides a Discord bot that generates paper titles from abstracts using a pre-trained language model. Users can interact with the bot using slash commands to receive suggested titles for their research abstracts.

## Features

- Slash command `/generate_title` to generate a title from a provided abstract.
- Bulk message deletion with `/clear` command.
- Easy integration with Discord servers.

## Prerequisites

- Python 3.8+
- `discord.py` library
- `python-dotenv`
- `torch`
- Any other dependencies listed in `requirements.txt`

Install all dependencies using:

```bash
pip install -r requirements.txt
```

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/abstract-to-title-generator.git
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a Discord bot and invite it to your server:**
   - Go to the [Discord Developer Portal](https://discord.com/developers/applications).
   - Create a new application and bot.
   - Copy your bot token.

5. **Add your Discord bot token to a `.env` file:**
   ```
   DISCORD_TOKEN=your_discord_bot_token
   ```

6. **Ensure the pre-trained model is available:**
   - Place your model files in the appropriate location (default: `model/` directory).
   - The bot uses the `Abstract2Title` class from `inference.py` for predictions.

7. **Run the bot:**
   ```bash
   python discord_bot.py
   ```

## Usage

- Use `/generate_title <abstract>` in your Discord server to get a generated title for your abstract.
- Use `/clear` to bulk delete recent messages in a channel.

## Project Contents

- `discord_bot.py` — Main Discord bot code.
- `inference.py` — Inference module for abstract-to-title generation.
- `Predict.ipynb` — Example notebook for running predictions outside Discord.
- `requirements.txt` — Python dependencies.
- `.env` — Environment file for your Discord bot token (not included; you must create this).
- `model/` — Directory for your pre-trained model files.

## License

This repository is released under the Apache License v2.0.