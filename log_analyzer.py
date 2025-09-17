import re
from collections import Counter

pattern = r"\[(.*?)\]\s+(\w+):\s+(.*)"

logs = []

with open("app.log", "r") as file:
    for line in file:
        match = re.match(pattern, line)
        if match:
            timestamp, level, message = match.groups()
            logs.append({"timestamp": timestamp, "level": level, "message": message})

print("Log Report")
print("=====================")

error_count = sum(1 for log in logs if log["level"] == "ERROR")
print(f"Total Errors: {error_count}")

warning_count = sum(1 for log in logs if log["level"] == "WARNING")
print(f"Total Warnings: {warning_count}")

error_messages = [log["message"] for log in logs if log["level"] == "ERROR"]
if error_messages:
    common_error, count = Counter(error_messages).most_common(1)[0]
    print(f"Most Common Error: '{common_error}' ({count} times)")
