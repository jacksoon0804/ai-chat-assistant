# Tools Manifest

Complete list of built-in tools with file paths.

## Core tools

| Tool class | Module path |
|---|---|
| `WebSearchTool` | `ai-chat-assistant.tools.web_search.web_search_tool` |
| `OpenURLTool` | `ai-chat-assistant.tools.open_url.open_url_tool` |
| `PlaywrightBrowserTool` | `ai-chat-assistant.tools.playwright_browser.playwright_browser_tool` |
| `BashTool` | `ai-chat-assistant.tools.bash.bash_tool` |
| `FileReadTool` | `ai-chat-assistant.tools.file_read.file_read_tool` |
| `EditFileTool` | `ai-chat-assistant.tools.edit_file.edit_file_tool` |
| `FileWriteTool` | `ai-chat-assistant.tools.file_write.file_write_tool` |
| `GlobSearchTool` | `ai-chat-assistant.tools.glob_search.glob_search_tool` |
| `GrepSearchTool` | `ai-chat-assistant.tools.grep_search.grep_search_tool` |
| `ToolSearchTool` | `ai-chat-assistant.tools.tool_search.tool_search_tool` |
| `AskUserTool` | `ai-chat-assistant.tools.ask_user.ask_user_tool` |
| `HumanReviewTool` | `ai-chat-assistant.tools.human_review.human_review_tool` |
| `PlannerTool` | `ai-chat-assistant.tools.planner.planner_tool` |
| `MemoryTool` | `ai-chat-assistant.tools.memory.memory_tool` |
| `WorkspaceFilesTool` | `ai-chat-assistant.tools.workspace_files.workspace_files_tool` |
| `CodeExecutionTool` | `ai-chat-assistant.tools.code_execution.code_execution_tool` |
| `ArtifactBuilderTool` | `ai-chat-assistant.tools.artifact_builder.artifact_builder_tool` |
| `SubAgentTool` | `ai-chat-assistant.tools.sub_agent.sub_agent_tool` |

## Reasoning helpers

| Tool class | Module path |
|---|---|
| `PromptTool` | `ai-chat-assistant.tools.prompt.prompt_tool` |
| `VerifierTool` | `ai-chat-assistant.tools.verifier.verifier_tool` |
| `ThoughtDecompositionTool` | `ai-chat-assistant.tools.thought_decomposition` |
| `EvidenceSynthesisTool` | `ai-chat-assistant.tools.evidence_synthesis` |
| `DecisionMatrixTool` | `ai-chat-assistant.tools.decision_matrix` |

## Third-party connectors

| Tool class | Service |
|---|---|
| `GmailTool` | Gmail |
| `GoogleCalendarTool` | Google Calendar |
| `GoogleDriveTool` | Google Drive |
| `SlackTool` | Slack |
| `LinearTool` | Linear |
| `JiraTool` | Jira |
| `NotionTool` | Notion |
| `ConfluenceTool` | Confluence |
| `CustomAPITool` | Arbitrary REST API |

All connectors use `ai-chat-assistant.integrations.CredentialStore` for auth.

## Related

- [Prebuilt tools guide](../guides/prebuilt-tools.md)
- [Custom tools guide](../guides/custom-tools.md)
