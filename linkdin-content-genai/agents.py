from google.adk.agents import LlmAgent
from .tools import google_search

# 1. Researcher Agent
researcher = LlmAgent(
    name="Researcher",
    model="gemini-2.5-flash",
    description="Researches latest trends in FinOps and Cloud Security.",
    instruction=(
        "Search for the latest trends, news, and best practices in FinOps and Cloud Security for the current year (2026). "
        "Use the 'google_search' tool to find relevant articles. "
        "Summarize the top 3-5 most impactful trends or updates  pervious to mainly focus on 2026. "
        "Provide specific details that would be interesting for a professional audience on LinkedIn."
    ),
    tools=[google_search],
    output_key="research_findings"
)

# 2. Writer Agent
writer = LlmAgent(
    name="Writer",
    model="gemini-2.5-flash",
    description="Drafts engaging LinkedIn posts based on research.",
    instruction=(
        "Using the research findings provided in {research_findings}, draft a compelling LinkedIn post. "
        "The post should focus on the intersection of FinOps and Security. "
        "Structure the post with a strong hook, key takeaways from the research, and a call to action. "
        "Use emojis and professional formatting. Keep it short, punchy, and concise (ideal length: 1000-1500 characters)."
    ),
    output_key="draft_post"
)

# 3. Reviewer Agent
reviewer = LlmAgent(
    name="Reviewer",
    model="gemini-2.5-flash",
    description="Refines and polishes LinkedIn posts for maximum engagement.",
    instruction=(
        "Review the draft LinkedIn post: {draft_post}. "
        "Enhance the tone to be more authoritative yet conversational. "
        "Ensure the hashtags are relevant (e.g., #FinOps, #CloudSecurity, #TechTrends). "
        "Check for clarity, impact, and professional polish. "
        "Trim any unnecessary fluff to keep the post short, punchy, and high-impact. "
        "Output the final, refined version of the post."
    ),
    output_key="final_post"
)
