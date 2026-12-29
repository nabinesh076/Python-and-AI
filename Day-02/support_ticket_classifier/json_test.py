import json

sample_result = """
{
    "category": "Billing",
    "priority": "High",
    "team": "Billing Support"
}
"""

try:
    result = json.loads(sample_result)

    required_fields = ["category", "priority", "team"]

    for field in required_fields:
        if field not in result:
            raise ValueError(f"Missing field: {field}")

    print("JSON validation successful!")
    print(result)

except (json.JSONDecodeError, ValueError) as error:
    print("JSON validation failed:", error)