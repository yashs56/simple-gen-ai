import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_text(prompt, max_tokens=100):
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=max_tokens,
        temperature=0.7
    )
    return response.choices[0].text.strip()

if __name__ == "__main__":
    print("Welcome to Simple Generative AI!")
    while True:
        prompt = input("\nEnter a prompt (or 'exit' to quit): ")
        if prompt.lower() == "exit":
            break
        result = generate_text(prompt)
        print(f"\nGenerated Text:\n{result}")