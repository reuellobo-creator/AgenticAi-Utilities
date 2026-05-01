import os
from dotenv import load_dotenv
from google.adk.agents import SequentialAgent, LlmAgent
from google.adk.apps import App
from .agents import researcher, writer, reviewer

# Load environment variables (for API keys)
load_dotenv()

# Define the Workflow using a SequentialAgent
# This ensures agents run in order: Research -> Write -> Review
workflow = SequentialAgent(
    name="PostGenerationWorkflow",
    sub_agents=[researcher, writer, reviewer]
)

# Root Agent: The main entry point for the user
# It can either be the workflow itself or a coordinator that delegates to the workflow.
root_agent = LlmAgent(
    name="FinOpsSecurityCoordinator",
    model="gemini-flash-latest",
    description="Main coordinator for generating LinkedIn posts about FinOps and Security.",
    instruction=(
        "You are an expert content strategist. Your goal is to generate a high-quality LinkedIn post "
        "about FinOps and Security trends in 2026. Delegate the task to your sub-agents to research, write, and refine the post."
    ),
    sub_agents=[workflow]
)

# Define the ADK App
app = App(
    name="linkedin_content_genai",
    root_agent=root_agent
)

if __name__ == "__main__":
    # To run this, ensure you have set your GOOGLE_API_KEY environment variable.
    print("Starting the LinkedIn Post Generator Agent...")
    
    # In a real ADK app, you might run the app using its built-in runner or CLI.
    # For local testing, we can invoke the root agent directly if supported by the SDK.
    # Typically: app.run() or similar.
    try:
        # Example of how to trigger a session if the SDK supports it directly
        # Note: Actual invocation depends on the ADK version and runtime.
        print("\nNote: To run this agent, use the ADK CLI or a supported runtime.")
        print("Example: adk run main.py")
    except Exception as e:
        print(f"Error: {e}")
