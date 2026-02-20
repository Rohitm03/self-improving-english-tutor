import subprocess
import json
import ollama
import os

RESULTS_FILE = "results.json"
PROMPT_FILE = "prompt.txt"
MAX_ITERATIONS = 1
PASS_THRESHOLD = 0.95   # safer than 1.0


# ==============================
# READ PROMPT FROM FILE
# ==============================

def read_prompt():
    if not os.path.exists(PROMPT_FILE):
        raise FileNotFoundError("prompt.txt not found.")

    with open(PROMPT_FILE, encoding="utf-8") as f:
        content = f.read()

    if "{{input}}" not in content:
        print("⚠ WARNING: {{input}} missing. Restoring automatically.")
        content = content.strip() + "\n\n{{input}}"
        with open(PROMPT_FILE, "w", encoding="utf-8") as f:
            f.write(content)

    return content.split("{{input}}")[0].strip()


# ==============================
# WRITE PROMPT BACK TO FILE
# ==============================

def write_prompt(formatted_instruction):
    final_prompt = f"""{formatted_instruction}

{{input}}"""

    with open(PROMPT_FILE, "w", encoding="utf-8") as f:
        f.write(final_prompt)


# ==============================
# RUN PROMPTFOO
# ==============================

def run_promptfoo():
    command = (
        f"npx promptfoo eval "
        f"--no-cache "
        f"--max-concurrency=3 "
        f"--output {RESULTS_FILE}"
    )

    result = subprocess.run(command, shell=True)

    print(f"Promptfoo exit code: {result.returncode}")

    # 0 = success, 100 = test failures
    if result.returncode not in [0, 100]:
        raise RuntimeError("Promptfoo execution failed.")


# ==============================
# ANALYZE RESULTS
# ==============================

def analyze_results():
    if not os.path.exists(RESULTS_FILE):
        raise FileNotFoundError("results.json not found.")

    with open(RESULTS_FILE, encoding="utf-8") as f:
        data = json.load(f)

    # Safe navigation
    prompts = data.get("results", {}).get("prompts", [])

    total_pass = 0
    total_fail = 0

    for p in prompts:
        metrics = p.get("metrics", {})
        total_pass += metrics.get("testPassCount", 0)
        total_fail += metrics.get("testFailCount", 0)

    total_tests = total_pass + total_fail
    score = total_pass / total_tests if total_tests > 0 else 0

    print(f"Pass: {total_pass}")
    print(f"Fail: {total_fail}")
    print(f"Score: {score:.2f}")

    return score


# ==============================
# VALIDATE FORMAT
# ==============================

def is_valid_format(text):
    required_sections = [
        "### IDENTITY",
        "### PURPOSE",
        "### BEHAVIOR RULES",
        "### RESPONSE STYLE",
    ]

    return all(section in text for section in required_sections)


# ==============================
# IMPROVE SYSTEM INSTRUCTION
# ==============================

def improve_prompt(current_instruction):
    meta_prompt = f"""
You are a prompt optimization expert.

Here is the current system instruction:

----------------------
{current_instruction}
----------------------

You must return the improved prompt using EXACTLY this format:

### IDENTITY
...

### PURPOSE
...

### BEHAVIOR RULES
(numbered list)

### RESPONSE STYLE
(bullet points)

You MUST:
- Preserve the assistant name "Ms Curie"
- Preserve the structured section headers exactly
- Keep {{input}} outside the improved instruction
- Make minimal changes necessary
- Preserve warm tone for children

You MUST NOT:
- Change section headers
- Remove sections
- Add new sections
- Remove the name Ms Curie
- Increase verbosity significantly

TEST RESULTS:
- Some test cases are failing due to inconsistent formatting or missing requirements
- The assistant needs to better handle both grammar corrections and general questions
- Some responses are too verbose or not focused enough

YOUR TASK:
1. Analyze the current instruction
2. Identify areas for improvement while maintaining the core identity
3. Return an enhanced version that:
   - Makes the rules more explicit
   - Ensures consistent formatting
   - Handles edge cases better
   - Maintains a warm, encouraging tone

Return ONLY the formatted prompt content (without {{input}}).
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": meta_prompt}],
        options={"temperature": 0.3}
    )

    return response["message"]["content"].strip()


# ==============================
# MAIN LOOP
# ==============================

def main():
    previous_score = 0
    
    # Run initial test first
    print("\n==============================")
    print("Initial Test")
    print("==============================")
    run_promptfoo()
    
    for iteration in range(1, MAX_ITERATIONS + 1):
        print("\n==============================")
        print(f"Iteration {iteration}")
        print("==============================")

        # Analyze results from the previous run
        score = analyze_results()
        
        current_instruction = read_prompt()

        if score >= PASS_THRESHOLD:
            print("🎉 Pass threshold reached!")
            break

        if score <= previous_score and iteration > 1:
            print("⚠ No improvement detected. Stopping optimization.")
            break

        print("Improving system instruction...")
        improved_instruction = improve_prompt(current_instruction)

        if not is_valid_format(improved_instruction):
            print("⚠ Invalid format returned. Keeping previous instruction.")
            break

        write_prompt(improved_instruction)
        
        # Run tests with the improved prompt
        run_promptfoo()

        previous_score = score

    print("\nFinal instruction saved to prompt.txt")

if __name__ == "__main__":
    main()
