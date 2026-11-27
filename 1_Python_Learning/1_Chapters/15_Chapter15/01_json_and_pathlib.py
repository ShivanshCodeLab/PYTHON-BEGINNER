import json
from pathlib import Path

data = {"course": "Python", "chapters": 18, "free": True}
json_str = json.dumps(data, indent=2)
print(json_str)

parsed = json.loads(json_str)
print("Chapters:", parsed["chapters"])
print("Current Path:", Path(".").resolve().name)
