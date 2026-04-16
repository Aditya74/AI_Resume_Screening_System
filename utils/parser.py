import json

def parse_output(output):
    try:
        return json.loads(output.content)
    except:
        return {"error": "Parsing failed", "raw": output.content}