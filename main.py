import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import *
from call_function import *
import json

def main():
    print("Hello from aiagent!")
    #loading environment and establishing API key for openAI
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key == None:
        raise RuntimeError("no API key found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        )
    #initializing parser for user input
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}, 
    ]

    #processing stored message to AI agent
    for _ in range(20):    
        response = client.chat.completions.create(
            model="openrouter/free", 
            messages=messages, 
            tools=available_functions,
        )
        if response.usage == None:
            raise RuntimeError("no tokens used")
        else:
            message = response.choices[0].message
            messages.append(message)
            if args.verbose == True:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage.prompt_tokens}")
                print(f"Response tokens: {response.usage.completion_tokens}")
                
            if message.tool_calls != None:
                for tool_call in message.tool_calls:
                    function_args = json.loads(tool_call.function.arguments or "{}")
                    result_message = call_function(tool_call, args.verbose)
                    messages.append(result_message)
            else:
                if not result_message['content']:
                    raise Exception(f"Error: function call for {tool_call.function.name} did not return content")
                if args.verbose == True:
                    print(f"-> {result_message['content']}")

                print(response.choices[0].message.content)
                break
            if not result_message['content'] and _ == 20:
                sys.exit(1)
                
if __name__ == "__main__":
    main()
