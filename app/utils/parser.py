import json
import re


def extract_json(text: str):
    """
    Extract JSON from LLM output safely.
    """
    try:
        # Try direct parse
        return json.loads(text)
    except:
        pass

    # Try extracting JSON block
    try:
        match = re.search(r"\{.*\}|\[.*\]", text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except:
        pass

    return None