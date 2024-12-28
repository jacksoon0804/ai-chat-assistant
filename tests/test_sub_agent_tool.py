from ai-chat-assistant import SubAgentTool
from ai-chat-assistant.llms import SimpleEchoLLM


def test_sub_agent_tool_uses_nested_llm() -> None:
    tool = SubAgentTool(llm=SimpleEchoLLM())
    result = tool.run(
        context=type("Ctx", (), {"prompt": "parent"})(), task="Summarize this"
    )
    assert result.metadata["delegated"] is True
