# Gemini Tool-Calling Calculator

## Overview
An interactive AI calculator built using Python and Google's Gemini API. It uses function calling to select and execute Python functions for mathematical operations.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- AI-powered tool selection
- Interactive chatbot interface
- Handles division by zero

## Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- Python functions
- Function calling (Tool Calling)

## How It Works
The user enters a mathematical question. Gemini determines which Python function is required and supplies the necessary parameters. The function executes the calculation, and Gemini returns the result to the user.

## How to Run
1. Install dependencies:
   `pip install google-genai python-dotenv`

2. Create a `.env` file and add your Gemini API key:
   `GEMINI_API_KEY=your_api_key`

3. Run the application:
   `python main.py`

4. Type mathematical questions and type `exit` to quit.
