import json

# 1. JSON file read pannu
with open("data.json") as f:
    students = json.load(f)

# 2. Filter: marks >= 60 mattum
passed = [s for s in students if s["marks"] >= 60]

# 3. Sort: marks descending
passed = sorted(passed, key=lambda s: s["marks"], reverse=True)

# 4. Print + output file save
print(passed)
with open("output.json", "w") as f:
    json.dump(passed, f, indent=2)