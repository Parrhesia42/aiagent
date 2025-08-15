import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info


# parse command line arguments
def parse_arguments():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("-v","--verbose", help="output extra details", action="store_true")
    parser.add_argument("prompt", help="user's prompt to AI")
    args = parser.parse_args()
    return args


def main():
    load_dotenv()
    
    args = parse_arguments()
    user_prompt = args.prompt
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

#   old escape and description will clean in future
#    if not args:
#        print("AI Code Assistant")
#        print('\nUsage: python main.py "your prompt here"')
#        print('Example: python main.py "How do I build a calculator app?"')
#        sys.exit(1)
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
        ]
)
    

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]

    response = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt), 
    )
    if args.verbose == True:
        print(f'User prompt: {user_prompt}')
        print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
        print(f'Response tokens: {response.usage_metadata.candidates_token_count}')

       
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
