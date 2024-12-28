from importlib import import_module

from ai-chat-assistant import (
    AskUserTool,
    ArtifactBuilderTool,
    CodeExecutionTool,
    HumanReviewTool,
    MemoryTool,
    OpenURLTool,
    PlannerTool,
    PlaywrightBrowserTool,
    PromptTool,
    ToolSearchTool,
    VerifierTool,
    WebSearchTool,
    WorkspaceFilesTool,
)
from ai-chat-assistant.llms import SimpleEchoLLM
from ai-chat-assistant.tools.artifact_builder import ARTIFACT_BUILDER_PROMPT
from ai-chat-assistant.tools.ask_user import ASK_USER_PROMPT
from ai-chat-assistant.tools.code_execution import CODE_EXECUTION_PROMPT
from ai-chat-assistant.tools.human_review import HUMAN_REVIEW_PROMPT
from ai-chat-assistant.tools.memory import MEMORY_TOOL_PROMPT
from ai-chat-assistant.tools.open_url import OPEN_URL_PROMPT
from ai-chat-assistant.tools.planner import PLANNER_PROMPT
from ai-chat-assistant.tools.playwright_browser import PLAYWRIGHT_BROWSER_PROMPT
from ai-chat-assistant.tools.prompt import PROMPT_TOOL_PROMPT
from ai-chat-assistant.tools.sub_agent import SUB_AGENT_PROMPT
from ai-chat-assistant.tools.tool_search import TOOL_SEARCH_PROMPT
from ai-chat-assistant.tools.verifier import VERIFIER_PROMPT
from ai-chat-assistant.tools.web_search import WEB_SEARCH_PROMPT
from ai-chat-assistant.tools.workspace_files import WORKSPACE_FILES_PROMPT


def test_all_builtin_tools_have_default_prompt_text() -> None:
    tools = [
        WebSearchTool(provider="duckduckgo"),
        OpenURLTool(),
        AskUserTool(),
        HumanReviewTool(),
        MemoryTool(),
        PlannerTool(),
        PlaywrightBrowserTool(),
        PromptTool(),
        VerifierTool(),
        ArtifactBuilderTool(),
        CodeExecutionTool(),
        ToolSearchTool(),
        WorkspaceFilesTool(),
    ]
    for tool in tools:
        assert getattr(tool, "prompt", "").strip()


def test_custom_prompt_override_is_supported() -> None:
    tool = OpenURLTool(prompt="Custom URL guidance")
    assert tool.prompt == "Custom URL guidance"


def test_each_tool_package_exposes_prompt_module() -> None:
    modules = [
        "ai-chat-assistant.tools.artifact_builder.prompt",
        "ai-chat-assistant.tools.ask_user.prompt",
        "ai-chat-assistant.tools.code_execution.prompt",
        "ai-chat-assistant.tools.human_review.prompt",
        "ai-chat-assistant.tools.memory.prompt",
        "ai-chat-assistant.tools.open_url.prompt",
        "ai-chat-assistant.tools.planner.prompt",
        "ai-chat-assistant.tools.playwright_browser.prompt",
        "ai-chat-assistant.tools.prompt.prompt",
        "ai-chat-assistant.tools.sub_agent.prompt",
        "ai-chat-assistant.tools.tool_search.prompt",
        "ai-chat-assistant.tools.verifier.prompt",
        "ai-chat-assistant.tools.web_search.prompt",
        "ai-chat-assistant.tools.workspace_files.prompt",
    ]
    for module_name in modules:
        module = import_module(module_name)
        assert module is not None


def test_builtin_tools_use_local_prompt_constants() -> None:
    assert WebSearchTool(provider="duckduckgo").prompt == WEB_SEARCH_PROMPT
    assert OpenURLTool().prompt == OPEN_URL_PROMPT
    assert AskUserTool().prompt == ASK_USER_PROMPT
    assert CodeExecutionTool().prompt == CODE_EXECUTION_PROMPT
    assert HumanReviewTool().prompt == HUMAN_REVIEW_PROMPT
    assert MemoryTool().prompt == MEMORY_TOOL_PROMPT
    assert PlannerTool().prompt == PLANNER_PROMPT
    assert PlaywrightBrowserTool().prompt == PLAYWRIGHT_BROWSER_PROMPT
    assert PromptTool().prompt == PROMPT_TOOL_PROMPT
    assert VerifierTool().prompt == VERIFIER_PROMPT
    assert ArtifactBuilderTool().prompt == ARTIFACT_BUILDER_PROMPT
    assert ToolSearchTool().prompt == TOOL_SEARCH_PROMPT
    assert WorkspaceFilesTool().prompt == WORKSPACE_FILES_PROMPT


def test_sub_agent_uses_local_prompt_constant() -> None:
    from ai-chat-assistant import SubAgentTool

    assert SubAgentTool(llm=SimpleEchoLLM()).prompt == SUB_AGENT_PROMPT
