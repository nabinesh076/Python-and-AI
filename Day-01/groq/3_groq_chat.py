
from groq import Groq

client = Groq()

print("Welcome to Groq Chat!")

while True:
    message = input("You: ")

    if message.lower() == "exit":
        print("Chat ended!")
        break

    response = client.chat.completions.create(
       model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": message}
        ]
    )

    print("AI:", response.choices[0].message.content)
