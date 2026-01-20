import os
from dotenv import load_dotenv
from droidrun import DroidAgent
# from droidrun.tools import AndroidToolset
from llama_index.llms.google_genai import GoogleGenAI

from agents.prompts import ASSIGNMENT_SUBMISSION_AGENT_GOAL
from config.agent_config import get_agent_config

load_dotenv()

async def run_assignment_agent() -> bool:
    try:
        llm = GoogleGenAI(
            api_key=os.environ["GEMINI_API_KEY"],
            model="gemini-1.5-pro",
        )

        # tools = AndroidToolset()

        agent = DroidAgent(
            goal=ASSIGNMENT_SUBMISSION_AGENT_GOAL(),
            llms=llm,
            # tools=tools,
            **get_agent_config()
        )

        result = await agent.run()

        print(f"Success: {result.success}")
        print(f"Reason: {result.reason}")
        print(f"Steps: {result.steps}")

        if result.output:
            print("Output:")
            print(result.output)

        return result.success

    except Exception as e:
        print(f"[ASSIGNMENT_AGENT_ERROR] {e}")
        return False
