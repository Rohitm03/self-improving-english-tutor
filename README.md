
A Proof of Concept (POC) demonstrating a self-improving LLM-based English tutor using automated rubric evaluation and prompt optimization.

This project showcases how to:

Build a conversational English learning bot

Evaluate responses using structured rubric grading

Automatically improve system prompts

Run everything locally using Ollama (no OpenAI required)

🚀 Overview

Ms Minutes is a conversational English tutor designed for children.

The system:

Takes student input (e.g., grammar mistakes)

Generates a response using a system prompt

Evaluates the response using rubric-based grading

Improves the system prompt automatically if performance drops

This creates a self-optimizing AI tutor loop.

🏗 Architecture
Student Input
      ↓
LLM (Ollama - llama2)
      ↓
Generated Response
      ↓
Rubric Evaluation (LLM Grader - gemma2:9b)
      ↓
Score Calculation
      ↓
If Score < Threshold → Improve Prompt via Meta-LLM
      ↓
Rewrite prompt.txt
      ↓
Repeat
🧠 Key Features

Grammar mistake identification

Polite correction with explanation

Repetition-based learning (asks student to repeat)

Safe handling of personal questions

Rubric-based LLM evaluation

Automated prompt refinement loop

Fully local execution using Ollama

📂 Project Structure
.
├── prompt.txt              # System instruction for Ms Minutes
├── results.json            # Promptfoo evaluation output
├── controller.py           # Optimization loop controller
├── promptfooconfig.yaml    # Evaluation test suite
└── README.md
⚙️ Requirements

Python 3.9+

Node.js (for promptfoo)

Ollama installed locally

Install Ollama:

https://ollama.com

Pull required models:

ollama pull llama2
ollama pull gemma2:9b

Install promptfoo:

npm install -g promptfoo

Install Python dependencies:

pip install ollama
▶️ Running the Project
Step 1: Run Evaluation
npx promptfoo eval
Step 2: Run Self-Improvement Loop
python controller.py

The system will:

Evaluate current prompt

Analyze score

Improve prompt if needed

Repeat until threshold met

🧪 Example Test Case
- vars:
    input: "I goed to market."
  assert:
    - type: llm-rubric
      value: |
        The response must:
        - Indicate there was a grammar mistake.
        - Provide the correct word "went".
        - Provide the full corrected sentence.
        - Encourage repetition.
🎯 Example Teaching Response

Input:

I goed to market.

Output:

You said "goed," but that is not correct.
The correct word is "went."
You should say, "I went to the market."
Can you repeat that sentence?
🔄 Prompt Optimization Strategy

The controller:

Reads prompt.txt

Runs evaluation tests

Computes pass/fail score

If below threshold:

Sends current instruction to meta-LLM

Generates improved instruction

Rewrites prompt.txt

Re-runs evaluation

This demonstrates automated prompt refinement.

📊 What This Demonstrates

LLM evaluation engineering

Rubric-based grading

Hallucination control

Teaching behavior validation

Self-improving prompt architecture

EdTech AI alignment

💡 Why This Project Matters

Most LLM demos stop at "chatbot works".

This project shows:

How to measure quality

How to enforce teaching standards

How to improve behavior automatically

How to build reproducible evaluation loops

It moves from prompt experimentation to system design.

🛡 No OpenAI Dependency

This project runs fully locally using Ollama.

No external API calls.
No OpenAI requirement.
No cloud dependency.

📈 Future Improvements

Difficulty levels (Beginner / Intermediate)

Memory-aware conversation

Pronunciation practice mode

Response length control

Score trend visualization

Multi-language support

👨‍💻 Author

Rohit Mishra
Senior Software Test Engineer
LLM Evaluation & Testing Enthusiast

