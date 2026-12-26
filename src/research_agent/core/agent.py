from dotenv import load_dotenv
from google import genai
from google.genai import types
import os
import json
from typing import Literal

from google.genai._gaos.types.interactions import Interaction

stream_mode: Literal[False] = False

is_env_load = load_dotenv()
GEMINI_API = os.getenv("GEMINI_API")


def multiply(a: float, b: float) -> float:
    return a * b


def add(a: float, b: float) -> float:
    return a + b


multiply_tool = {
    "type": "function",
    "name": "multiply",
    "description": "Multiply two numbers",
    "parameters": {
        "type": "object",
        "properties": {
            "a": {"type": "number"},
            "b": {"type": "number"},
        },
        "required": ["a", "b"],
    },
}

add_tool = {
    "type": "function",
    "name": "add",
    "description": "Add two numbers",
    "parameters": {
        "type": "object",
        "properties": {
            "a": {"type": "number"},
            "b": {"type": "number"},
        },
        "required": ["a", "b"],
    },
}

tool_registry = {
    "multiply": multiply,
    "add": add,
}

client = genai.Client(
    api_key=GEMINI_API,
)

user_input = "what is 4 times 5 and what is 4 plus 5?"
previous_id = None

while True:
    interaction1 = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=user_input,
        tools=[multiply_tool, add_tool],
        previous_interaction_id=previous_id,
        stream=stream_mode,
    )

    function_results = []

    if interaction1.steps is not None:
        for step in interaction1.steps or []:
            if step.type == "function_call":
                print("Function: ", step.name)
                print("Argument: ", step.arguments)

                result = tool_registry[step.name](**step.arguments)
                function_results.append(
                    {
                        "type": "function_result",
                        "name": step.name,
                        "call_id": step.id,
                        "result": [{"type": "text", "text": json.dumps(result)}],
                    }
                )
    if not function_results:
        break

    user_input = function_results
    previous_id = interaction1.id


print(interaction1.output_text)
