# 🚀 FinOps & Cloud Security LinkedIn Agent

An autonomous multi-agent system powered by the **Google Agent Development Kit (ADK)**. This agent researches the latest trends in FinOps and Cloud Security for 2026 and generates high-impact, professional LinkedIn posts.

## 🌟 Features
- **Multi-Agent Hierarchy**: Orchestrated by a Coordinator agent managing Researcher, Writer, and Reviewer sub-agents.
- **Real-Time Web Search**: Powered by `duckduckgo-search` for robust, current data retrieval.
- **Smart Formatting**: Automatically includes hooks, key takeaways, professional emojis, and relevant hashtags.
- **ADK Discovery Ready**: Optimized file structure for seamless loading via the ADK Web UI.

## 🛠️ Tech Stack
- **Framework**: [Google ADK](https://adk.dev/)
- **LLM**: Google Gemini 
- **Search**: DuckDuckGo Search API (via `duckduckgo-search`)
- **Environment**: Python 3.10+

## 🚀 Getting Started

### 1. Installation
Clone the repository and install the dependencies:
```bash
pip install -r requirements.txt
```

### 2. Environment Configuration
Create a `.env` file in the root directory:
```bash
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 3. Run via ADK Web UI
Launch the interactive web interface to chat with the agent:
```bash
adk web .
```
Then navigate to `http://127.0.0.1:8000` in your browser.

### 4. Run via CLI
Alternatively, run the agent directly in your terminal:
```bash
adk run .
```

## 🤖 Agent Workflow
1. **Researcher**: Scours the web for 2026 trends in Cloud Financial Management and Security.
2. **Writer**: Synthesizes findings into a short, punchy LinkedIn draft.
3. **Reviewer**: Polishes the tone, adds hashtags, and ensures maximum professional impact.

## 📄 License
MIT
