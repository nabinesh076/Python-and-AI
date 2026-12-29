
import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

system_rule = """
You are a Python tutor.
Explain in 2 short sentences.
Give one simple example.
"""

response1 = model.prompt(
    "What is a Python list?",
    system=system_rule
)

print("LIST RESPONSE:")
print(response1.text())

response2 = model.prompt(
    "What is a Python dictionary?",
    system=system_rule
)

print("\nDICTIONARY RESPONSE:")
print(response2.text())
