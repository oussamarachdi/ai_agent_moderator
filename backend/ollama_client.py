import subprocess
import json

def query_ollama(prompt:str, model="phi3:3.8b"):
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt.encode(),
        capture_output=True
    )

    output = result.stdout.decode().strip()

    try:
        response = json.loads(output)
    except json.JSONDecodeError:
        return {"raw_response": output}

