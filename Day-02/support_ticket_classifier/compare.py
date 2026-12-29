import json
from pathlib import Path
from groq import Groq

client = Groq()

file_path = Path(__file__).parent / "tickets.json"

with open(file_path, "r") as file:
    tickets = json.load(file)

zero_shot_prompt = """
Classify the customer support ticket.

Use ONLY these categories:
Account, Billing, Technical, Security.

Use ONLY these priorities:
High, Medium, Low.

Use ONLY these teams:
Account Support, Billing Support,
Technical Support, Security Support.

Return only JSON with:
category, priority, team.
"""

few_shot_prompt = """
Classify the customer support ticket.

Examples:

Ticket: I cannot login to my account.
Output:
{"category":"Account","priority":"Medium","team":"Account Support"}

Ticket: My payment was deducted twice.
Output:
{"category":"Billing","priority":"High","team":"Billing Support"}

Ticket: My account was hacked.
Output:
{"category":"Security","priority":"High","team":"Security Support"}

Ticket: My application crashes.
Output:
{"category":"Technical","priority":"High","team":"Technical Support"}

Ticket: I want to change my delivery address.
Output:
{"category":"Account","priority":"Low","team":"Account Support"}

Use ONLY these categories:
Account, Billing, Technical, Security.

Use ONLY these priorities:
High, Medium, Low.

Use ONLY these teams:
Account Support, Billing Support,
Technical Support, Security Support.

Return only valid JSON.
"""

for ticket in tickets:
    print("\nTicket:", ticket["message"])

    for name, prompt in [
        ("Zero-shot", zero_shot_prompt),
        ("Few-shot", few_shot_prompt)
    ]:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": ticket["message"]}
            ],
            response_format={"type": "json_object"}
        )

        result = json.loads(
            response.choices[0].message.content
        )

        print(name, ":", result)