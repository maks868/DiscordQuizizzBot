# DiscordQuizzizBot

## Project Description

DiscordQuizzizBot is a Python Discord bot that integrates with Quizizz (quizzes) and allows running/taking quizzes directly on a Discord server. It works with `discord.py` or a similar library and processes participants' answers in real time.

## Installation and Running Instructions

1. Clone the repository

   ```
   git clone https://github.com/polinareva/DiscordQuizzizBot
   ```
2. Navigate to the project folder

   ```
   cd DiscordQuizzizBot
   ```
3. Create a virtual environment

   ```
   python -m venv venv
   ```
4. Activate the virtual environment

   * Windows:

     ```
     venv\Scripts\activate
     ```
   * macOS/Linux:

     ```
     source venv/bin/activate
     ```
5. Install dependencies

   ```
   pip install -r requirements.txt
   ```
6. Configure the bot

   * Rename `config.py` if needed
   * Insert the Discord token and other keys/settings
7. Run the bot

   ```
   python main.py
   ```

## Project Structure

```mermaid
graph TD
    A[DiscordQuizzizBot] --> B[modules/]
    A --> C[static/json/]
    A --> D[utils/]
    A --> E[config.py]
    A --> F[main.py]
    A --> G[requirements.txt]
    A --> H[.gitignore]
```

## Module Documentation

### main.py

Starts the bot, registers commands and Discord events. Handles connection to the Discord API and initial setup of all components.

### config.py

Contains settings:
 - Discord token
 - Command prefixes
 - Quizizz API parameters (if any)

### modules/

Command and interaction logic:
 - Starting a quiz
 - Receiving and checking answers
 - Displaying results

### static/json/

Static data:
 - Question templates
 - Possible answers
 - Other resources needed for quizzes

### utils/

Helper functions:
 - Data parsing
 - Utilities for requests and formatting
 - General helper methods

## Project Summary

DiscordQuizzizBot is a ready-to-use basic Discord bot for quizzes with Quizizz-like functionality. Easy to deploy, modular, and suitable for integrating quizzes into a Discord community.
