import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-4-hydrogen",
]

def generate_with_fallback(messages, config):
    last_err = None
    for model in MODELS:
        try:
            return client.models.generate_content(
                model=model,
                contents=messages,
                config=config,
            )
        except APIError as e:
            if e.code in (429, 503):
                last_err = e
                continue
            raise
    raise last_err

def main():
    args = [arg for arg in sys.argv[1:] if arg != "--verbose"]
    verbose_flag = "--verbose" in sys.argv[1:]

    if not args:
        print("I need a prompt!")
        sys.exit(1)

    prompt = " ".join(args)

    system_prompt = """You're a helpful coding agent.
    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:
    - List files and directories
    - Read contents of a file
    - Write to a file (create or update)
    - Run a python file with optional arguments

    All paths you provide should be relative to working directory.
    You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
    )

    max_iters = 20
    for _ in range(max_iters):
        response = generate_with_fallback(messages, config)

        if response is None or response.usage_metadata is None:
            print("response is malformed")
            return

        if verbose_flag:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                if candidate and candidate.content:
                    messages.append(candidate.content)

        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_flag)
                messages.append(result)
        else:
            print(response.text)
            return

if __name__ == "__main__":
    main()