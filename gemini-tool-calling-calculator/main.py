from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def add_numbers(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def subtract_numbers(a: float, b: float) -> float:
    """Subtract the second number from the first."""
    return a - b


def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def divide_numbers(a: float, b: float) -> float:
    """Divide the first number by the second."""
    if b == 0:
        return 0
    return a / b


tools = [
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers
]

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        tools=tools
    )
)

while True:
    question=input("You:")
    if question.lower()=="exit":
        break

    response=chat.send_message(question)

    print("Gemini:",response.text)
    

