import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("api key was not provided")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
                ),
            )

    if response.usage_metadata == None:
        raise RuntimeError("failed to fetch metadata")
    if not response.function_calls:
        print("Response:")
        print(response.text)
        return

    function_results = []
# def call_function(function_call, verbose=False):
    for function_call in response.function_calls:
        if args.verbose:
            function_call_result = call_function(function_call, True)
        else:
            function_call_result = call_function(function_call)
        if not function_call_result.parts:
            raise Exception("function_call_result is Empty")

        if function_call_result.parts[0].function_response == None:
            raise Exception("function_call_result.parts[0].function_response is None")

        function_response_object = function_call_result.parts[0].function_response.response
        if function_response_object == None:
            raise Exception("function_call_result.parts[0].function_response.response is None")

        function_results.append(function_call_result.parts[0])
        # print(f"Calling function: {function_call.name}({function_call.args})")

    if args.verbose:
        print(f"-> {function_call_result.parts[0].function_response.response}")
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
