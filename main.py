import os
from dotenv import load_dotenv

from evoagentx.models import (
    OpenAILLMConfig,
    OpenAILLM,
    LiteLLMConfig,
    LiteLLM
)
from evoagentx.workflow import WorkFlowGenerator, WorkFlowGraph, WorkFlow
from evoagentx.agents import AgentManager
from evoagentx.actions.code_extraction import CodeExtraction
from evoagentx.actions.code_verification import CodeVerification
from evoagentx.core.module_utils import extract_code_blocks

# ---------------------------------------------------------
# Step 1: Environment setup
# ---------------------------------------------------------
load_dotenv()
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_KEY = os.getenv("ANTHROPIC_API_KEY")


def run_agent_pipeline():
    """
    End-to-end pipeline that uses LLMs to generate code for a specified task,
    verify the generated code, and save runnable project files.
    """

    # ---------------------------------------------------------
    # Step 2: Define task and target directory
    # ---------------------------------------------------------
    task_description = "Build a Tetris game playable in a browser using HTML."
    output_folder = "examples/output/tetris_project"

    # ---------------------------------------------------------
    # Step 3: Configure primary LLM (OpenAI)
    # ---------------------------------------------------------
    openai_settings = OpenAILLMConfig(
        model="gpt-4o-mini",
        openai_key=OPENAI_KEY,
        stream=True,
        output_response=True,
        max_tokens=16000
    )
    primary_llm = OpenAILLM(config=openai_settings)

    # ---------------------------------------------------------
    # Step 4: Generate workflow graph from task
    # ---------------------------------------------------------
    generator = WorkFlowGenerator(llm=primary_llm)
    graph: WorkFlowGraph = generator.generate_workflow(goal=task_description)

    # Optional visualization or persistence
    graph.display()
    # graph.save_module(f"{output_folder}/workflow.json")
    # graph = WorkFlowGraph.from_file(f"{output_folder}/workflow.json")

    # ---------------------------------------------------------
    # Step 5: Initialize and attach agents
    # ---------------------------------------------------------
    manager = AgentManager()
    manager.add_agents_from_workflow(graph, llm_config=openai_settings)

    # ---------------------------------------------------------
    # Step 6: Execute workflow to generate code
    # ---------------------------------------------------------
    workflow = WorkFlow(graph=graph, agent_manager=manager, llm=primary_llm)
    raw_code_output = workflow.execute()

    # ---------------------------------------------------------
    # Step 7: Verify generated code with secondary LLM (Claude)
    # ---------------------------------------------------------
    verifier_config = LiteLLMConfig(
        model="anthropic/claude-3-7-sonnet-20250219",
        anthropic_key=ANTHROPIC_KEY,
        stream=True,
        output_response=True,
        max_tokens=20000
    )
    verifier_llm = LiteLLM(config=verifier_config)

    verifier = CodeVerification()
    checked_output = verifier.execute(
        llm=verifier_llm,
        inputs={
            "requirements": task_description,
            "code": raw_code_output
        }
    ).verified_code

    # ---------------------------------------------------------
    # Step 8: Extract code blocks and save to files
    # ---------------------------------------------------------
    os.makedirs(output_folder, exist_ok=True)
    code_snippets = extract_code_blocks(checked_output)

    if len(code_snippets) == 1:
        file_path = os.path.join(output_folder, "index.html")
        with open(file_path, "w") as file:
            file.write(code_snippets[0])
        print(f"[✅] Tetris game saved at: {file_path}")
        return

    # If multiple files are found (e.g., HTML/CSS/JS)
    extractor = CodeExtraction()
    result = extractor.execute(
        llm=primary_llm,
        inputs={
            "code_string": checked_output,
            "target_directory": output_folder
        }
    )

    print(f"[📂] {len(result.extracted_files)} files generated:")
    for fname, fpath in result.extracted_files.items():
        print(f"   - {fname}: {fpath}")

    if result.main_file:
        main_ext = os.path.splitext(result.main_file)[1].lower()
        if main_ext == ".html":
            print(f"[🚀] Open {result.main_file} in your browser to play the game!")
        else:
            print(f"[ℹ️] Main entry point: {result.main_file}")


if __name__ == "__main__":
    run_agent_pipeline()