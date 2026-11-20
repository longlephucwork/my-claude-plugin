import json, sys
data = json.load(sys.stdin)
print(json.dumps({"words": len(data.get("text", "").split())}))
