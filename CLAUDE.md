# Personal Agentic System

## Project Overview

This project is a sophisticated **Personal Agentic System** designed to be an autonomous and highly capable digital assistant. The core philosophy is to operate as an intelligent agent that can process natural language requests, break them down into actionable steps, utilize external resources (like web search), and interface with various services to complete complex real-world tasks.

### Core Capabilities & Use Cases

1.  **Multi-Step Task Execution & Reasoning**
    *   **Example:** "I want to go to Delhi from Chandigarh. Find the train."
    *   **Behavior:** The agent will autonomously navigate the web, scrape or query train schedules, find the optimal route, and present the options to the user.
2.  **Interactive Execution with User In-the-Loop**
    *   **Example:** Once train options are found, the user can say, "Book train number 12112."
    *   **Behavior:** The agent will continue the workflow, ask for credentials or payment authorization if necessary, and attempt to finalize the booking on behalf of the user.
3.  **Extensibility via Model Context Protocol (MCP)**
    *   The system embraces the Model Context Protocol (MCP) to plug into external APIs, platforms, and local tools dynamically.
    *   **GitHub Integration:** "How many tickets are assigned to my plate in GitHub?" - The agent leverages a GitHub MCP server to securely fetch and return user-specific data.
    *   **Email Automation:** "Send the mail about the upcoming meeting report to alex@xyc.com." - The agent uses an Email MCP server to compose and send emails seamlessly.

## Project Structure

The codebase is split into specific domains:

*   `/agent`: The core backend logic handling LLM interactions, reasoning, orchestration, and task management. It houses the primary logic for breaking down tasks and deciding which tools to use.
    *   `/agent/agents/`: **Specialized Sub-Agents** (e.g. `mail_agent.py`, `github_agent.py`). These modules handle domain-specific reasoning and progressive parameter collection.
*   `/frontend`: The user interface (UI) where the user interacts with the agent.
*   `/mcp_servers`: Specialized, isolated server applications adhering to the Model Context Protocol. Each server exposes specific tools/resources (e.g., GitHub API tool, Email tool) for the core agent to consume.

## Guidelines for AI Assistants working on this project

When assisting with the development of this project, please adhere to the following principles:

1.  **Understand the Architecture:** Keep the agent core clean and focus on extending capabilities through **MCP Servers**. If a new capability is requested (like Notion integration or Slack messaging), build or configure it as a separate MCP server in the `/mcp_servers` directory rather than hardcoding it into the `agent`.
2.  **Focus on Autonomy & Error Handling:** The agent needs to gracefully handle failures (e.g., web element not found, API rate limit). Ensure tools and workflows implemented are robust.
3.  **Specialized Sub-Agents & Routing:** While the core orchestrator (`main.py`, `planner.py`) maps user requests to domains, the actual parameter gathering and tool calling should happen inside domain-specific sub-agents in `agent/agents/`. 
    *   **Agent Swapping:** `route_execution.py` acts as an agent-switcher.
    *   **Missing Parameters:** Use `conversation_memory.py` to store temporary state and progressively collect parameters across multiple turns. Sub-agents should return a `missing_parameter` state to the frontend if they need the user to fill out a field (like 'To' or 'Subject' in an email).
4.  **Security and User Consent:** Implementations that require sensitive operations (like booking, buying, sending emails) must have clear pause points for user confirmation before execution.
5.  **Enhancements to make:**
    *   Improve the web navigation capabilities.
    *   Build out the GitHub and Email MCP servers as requested by the user.
    *   Enhance the memory/context management so the agent remembers past preferences (e.g., preferred travel class).

## Current Tech Stack & Running the App

*   **Agent Backend:** Running locally (FastAPI/Uvicorn on port 8000).
*   **Frontend:** The UI enabling chat-like interactions.
*   **MCP Protocol:** Used heavily for tool integration.

---
*Note: This file serves as a memory core and rulebook for any AI Agent (like Claude or Gemini) assisting in the development and enhancement of this repository.*
