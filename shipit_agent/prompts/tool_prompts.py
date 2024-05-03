"""
Compatibility re-exports for tool prompts.

The per-tool package `prompt.py` modules are the source of truth so each tool
owns its own prompt contract. This module keeps the original centralized import
surface available for callers that still rely on `ai-chat-assistant.prompts`.
"""

from ai-chat-assistant.tools.artifact_builder.prompt import ARTIFACT_BUILDER_PROMPT
from ai-chat-assistant.tools.ask_user.prompt import ASK_USER_PROMPT
from ai-chat-assistant.tools.code_execution.prompt import CODE_EXECUTION_PROMPT
from ai-chat-assistant.tools.human_review.prompt import HUMAN_REVIEW_PROMPT
from ai-chat-assistant.tools.memory.prompt import MEMORY_TOOL_PROMPT
from ai-chat-assistant.tools.open_url.prompt import OPEN_URL_PROMPT
from ai-chat-assistant.tools.planner.prompt import PLANNER_PROMPT
from ai-chat-assistant.tools.playwright_browser.prompt import PLAYWRIGHT_BROWSER_PROMPT
from ai-chat-assistant.tools.prompt.prompt import PROMPT_TOOL_PROMPT
from ai-chat-assistant.tools.sub_agent.prompt import SUB_AGENT_PROMPT
from ai-chat-assistant.tools.tool_search.prompt import TOOL_SEARCH_PROMPT
from ai-chat-assistant.tools.verifier.prompt import VERIFIER_PROMPT
from ai-chat-assistant.tools.web_search.prompt import WEB_SEARCH_PROMPT
from ai-chat-assistant.tools.workspace_files.prompt import WORKSPACE_FILES_PROMPT

FUNCTION_TOOL_PROMPT = """
Call a direct Python function tool.

Use this when:
- a deterministic local function can solve the task directly
- code-free execution is preferable to a heavier tool or model call

Rules:
- pass only the needed arguments
- prefer these tools for stable utility operations
""".strip()

__all__ = [
    "ARTIFACT_BUILDER_PROMPT",
    "ASK_USER_PROMPT",
    "CODE_EXECUTION_PROMPT",
    "FUNCTION_TOOL_PROMPT",
    "HUMAN_REVIEW_PROMPT",
    "MEMORY_TOOL_PROMPT",
    "OPEN_URL_PROMPT",
    "PLANNER_PROMPT",
    "PLAYWRIGHT_BROWSER_PROMPT",
    "PROMPT_TOOL_PROMPT",
    "SUB_AGENT_PROMPT",
    "TOOL_SEARCH_PROMPT",
    "VERIFIER_PROMPT",
    "WEB_SEARCH_PROMPT",
    "WORKSPACE_FILES_PROMPT",
]
