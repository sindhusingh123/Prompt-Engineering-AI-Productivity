# JSON Output Example

import json

student = {
    "name": "Sindhu",
    "course": "Computer Science",
    "module": "Prompt Engineering",
    "level": "Beginner"
}

print(json.dumps(student, indent=4))
