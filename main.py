import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.schema import schema_get_files_info
from functions.call_function import available_functions, call_function
import sys
def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[types.Content] = [
         types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]


    for _ in range(20):
        response = client.models.generate_content(
             model="gemini-2.5-flash",
             contents=messages,
             config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )

        if response.candidates:
           for candidate in response.candidates:
               if candidate.content:
                  messages.append(candidate.content)
        if not response.function_calls:
           print(response.text)
           return
        function_responses=[]
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            if not function_call_result.parts:
               raise Exception("Error: function_call_result.parts is empty")
            first_part=function_call_result.parts[0]
            if first_part.function_response is None:
               raise Exception("Error: function_response field is None")
            if first_part.function_response.response is None:
               raise Exception("Error: function_reponse.response data payload is None")

            function_responses.append(first_part)

            if args.verbose:
               print(f"-> {first_part.function_response.response}")
        if function_responses:
           messages.append(types.Content(role="user", parts=function_responses))
    print("Error: The agent exceeded the maximum limit of 20 loop iterations")
    sys.exit(1)


if __name__ == "__main__":
    main()
