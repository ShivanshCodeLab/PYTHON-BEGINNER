# Question: Serialize a Python dictionary to a JSON string and parse it back.
import json

user = {"id": 101, "name": "Kabir", "skills": ["Python", "C"]}
s = json.dumps(user)
obj = json.loads(s)
print(obj["name"], obj["skills"])
