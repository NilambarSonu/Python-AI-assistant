from dotenv import load_dotenv
load_dotenv()

import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def main():
    model = genai.GenerativeModel("gemini-2.0-flash-exp")  

    print("Hello! I am Marco, your AI assistant . ")
    print("Type 'exit' to quit.")
    print("I can chat with you and help with math! ")

    while True:
        user_input = input("\nYou : ").strip()
        if user_input.lower() == 'exit':
            break

        print("\nMarco: ", end="", flush=True)

        response = model.generate_content(
            user_input,
            stream=True
        )

        for chunk in response:
            if chunk.text:
                print(chunk.text, end="", flush=True)

        print()

if __name__ == "__main__":
    main()
