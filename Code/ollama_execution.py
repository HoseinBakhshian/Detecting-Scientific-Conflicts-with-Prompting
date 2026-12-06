
import json
import urllib.request
from pathlib import Path

# ==========================================
# 1. CONFIGURATION
# ==========================================

MODEL = "llama3.2:3b"

OLLAMA_URL = "http://localhost:11434/api/generate"

BASE_DIR = Path(__file__).parent

INPUT_DIR = BASE_DIR / "inputs"
PROMPT_DIR = BASE_DIR / "prompts"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


# ==========================================
# 2. READ TEXT FILES
# ==========================================

def read_file(file_path):

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    return file_path.read_text(
        encoding="utf-8"
    ).strip()


# ==========================================
# 3. SEND REQUEST TO OLLAMA
# ==========================================


def ask_ollama(prompt):

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.2,
            "num_ctx": 4096
        }
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(
        request,
        timeout=1200
    ) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    return result["response"]



# ==========================================
# 4. GET INPUT AND PROMPT FILES
# ==========================================

input_files = sorted(INPUT_DIR.glob("*.txt"))

prompt_files = sorted(PROMPT_DIR.glob("*.txt"))

print(f"Input files found: {len(input_files)}")
print(f"Prompt files found: {len(prompt_files)}")

if len(input_files) != 3:
    raise ValueError("Expected exactly 3 input text files.")

if len(prompt_files) != 2:
    raise ValueError("Expected exactly 2 prompt text files.")


# ==========================================
# 5. APPLY BOTH PROMPTS TO EACH INPUT
# ==========================================

for input_file in input_files:

    print("\n" + "=" * 50)
    print(f"Processing input: {input_file.name}")
    print("=" * 50)

    # Read the input text once
    input_text = read_file(input_file)

    for prompt_file in prompt_files:

        print(f"\nApplying prompt: {prompt_file.name}")

        try:

            # Read the instruction
            prompt_instructions = read_file(prompt_file)

            # Combine instructions and input text
            complete_prompt = f"""
{prompt_instructions}

========================================
INPUT TEXT
========================================

{input_text}

========================================
END OF INPUT
========================================

Now perform the requested task.
"""

            # Send request to Ollama
            answer = ask_ollama(complete_prompt)

            # Generate a separate output filename
            output_filename = (
                f"{input_file.stem}_{prompt_file.stem}.json"
            )

            output_path = OUTPUT_DIR / output_filename

            # Save response
            output_path.write_text(
                answer,
                encoding="utf-8"
            )

            print(f"Successfully saved: {output_filename}")

        except Exception as e:

            print(
                f"Error with {input_file.name} "
                f"and {prompt_file.name}: {e}"
            )

            continue


# ==========================================
# 6. FINISHED
# ==========================================

print("\n" + "=" * 50)
print("ALL TASKS COMPLETED")
print("=" * 50)

print("Expected number of outputs: 6")
print(f"Output directory: {OUTPUT_DIR}")
