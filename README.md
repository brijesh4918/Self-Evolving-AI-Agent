# 🧠 AI Code Generator & Evolve the agent

> **Created by: Brijesh Kargar**

This project demonstrates how to use **LLM-powered agents** to automatically generate, verify, and extract runnable code for a specific task — in this case, building a **browser-based Tetris game** using HTML.

The system uses:
- **OpenAI GPT-4o-mini** for planning and code generation
- **Anthropic Claude 3.7 Sonnet** for code verification
- **evoagentx** workflow, agent, and action modules to orchestrate everything

---

## 🚀 Features

- 🧠 **Automated code planning & generation** from a plain language task  
- ✅ **Code verification** using a second model for higher accuracy  
- 📂 **Automatic file extraction & saving**, ready to run  
- 🌐 Output HTML can be opened directly in the browser to play the game

---

## 🧰 Tech Stack

- [Python 3.9+](https://www.python.org/)
- [evoagentx](https://pypi.org/project/evoagentx/)
- OpenAI GPT models
- Anthropic Claude models
- dotenv for environment variable management

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-code-tetris.git
   cd ai-code-tetris

	2.	Create a virtual environment

python3 -m venv venv
source venv/bin/activate      # For macOS/Linux
venv\Scripts\activate         # For Windows


	3.	Install dependencies

pip install -r requirements.txt


	4.	Set up environment variables
Create a .env file in the root directory with:

    OPENAI_API_KEY=your_openai_key_here
    ANTHROPIC_API_KEY=your_anthropic_key_here



⸻

▶️ Usage

Run the pipeline to generate and verify the code:

python main.py

Once finished, the generated HTML and other files will be available in:

    examples/output/tetris_project/

Open the index.html file in your browser to play the game 🎮

⸻

📝 Project Structure

    .
    ├── examples/
    │   └── output/
    │       └── tetris_project/
    ├── main.py
    ├── requirements.txt
    ├── .env
    └── README.md


⸻

🧠 How It Works (Overview)

        1.	Task Definition – A natural language goal is provided.
        2.	Workflow Generation – The OpenAI model plans out a structured sequence.
        3.	Agent Execution – evoagentx agents generate the required code.
        4.	Code Verification – Claude double-checks the generated code.
        5.	Extraction & Saving – Code is parsed, split into files, and saved to disk.

⸻

📌 Notes

	•	Ensure your OpenAI and Anthropic API keys have enough quota.
	•	The verification step can take longer depending on model response time.
	•	You can adapt this pipeline to build React apps, Python scripts, or any other code project — just change the task_description.

⸻

🧑‍💻 Author

Brijesh Kargar
Building agentic AI systems for real-world automation 🚀
