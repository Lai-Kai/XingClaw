from dataclasses import dataclass, field
from typing import Literal, Optional, Union, Any

Api = str
Provider = str
StopReason = Literal["stop","length","toolUse","error","aborted"]
ThinkingLevel = Literal["minimal","low","medium","high","xhigh"]

@dataclass
class Cost:
    input: float = 0.0
    output: float = 0.0
    cache_read: float = 0.0
    cache_write: float = 0.0
    total: float = 0.0

@dataclass
class Usage:
    input: int = 0
    output: int = 0
    cache_read: int = 0
    cache_write:int = 0
    total_token:int = 0
    cost: Cost = field(default_factory=Cost)

@dataclass
class TextContent:
    type: Literal["text"] = "text"
    text: str = ""
    text_signature: Optional[str] = None

@dataclass
class ThinkingContent:
    type: Literal["thinking"] = "thinking"
    thinking: str = ""
    thinking_signature: Optional[str] = None
    redacted:bool = False

@dataclass
class ImageContent:
    type: Literal["image"] = "image"
    data: str = ""
    mime_type: str = "image/png"

@dataclass
class ToolCall:
    type: Literal["toolCall"] = "toolCall"
    id: str = ""
    name: str = ""
    arguments: dict[str,Any] = field(default_factory=dict)

AssistantBlock = Union[TextContent, ThinkingContent,ToolCall]
UserBlock = Union[TextContent, ImageContent]
ToolResultBlock = Union[TextContent, ImageContent]

@dataclass
class UserMessage:
    role: Literal["user"] = "user"
    content: Union[str, list[UserBlock]] = ""
    timestamp: int = 0

@dataclass
class AssistanrMessage:
    role: Literal["assistant"] = "assistant"
    content: list[AssistantBlock] = field(default_factory=list)
    api: Api = ""
    provider: Provider = ""
    model: str = ""
    usage: Usage = field(default_factory=Usage)
    stop_reason: StopReason = "stop"
    response_id: Optional[str] = None
    error_meassage: Optional[str] = None
    timestamp: int = 0


@dataclass
class ToolResultMessage:
    role: Literal["toolResult"] = "toolResult"
    tool_call_id: str = ""
    tool_call_name: str = ""
    content: list[ToolResultBlock] = field(default_factory=list)
    is_erroe: bool = False
    details: Any = None
    timestamp: int = 0

Message = Union[UserMessage,AssistanrMessage,ToolResultMessage]

@dataclass
class Tool:
    name: str
    description: str
    parameters: dict[str,Any]

@dataclass
class Context:
    message: list[Message]
    system_prompt: Optional[str] = None
    tools: Optional[list[Tool]] = None

@dataclass
class StreamOptions:
    temperature: Optional[float] = None
    max_tokens: Optional[int] = None
    api_key: Optional[str] = None
    headers: Optional[dict[str, str]] = None
    timeout_seconds: Optional[float] = None
    session_id: Optional[str] = None

@dataclass
class SimpleStreamOptions(StreamOptions):
    reasoning: Optional[ThinkingLevel] = None

@dataclass
class Model:
    id: str
    name: str
    api: Api
    provider: Provider
    base_url: str
    reasoning: bool
    input: list[Literal["text","image"]]
    context_window: int
    max_tokens: int
    cost: Cost = field(default_factory=Cost)
    headers: Optional[dict[str, str]] = None
    compat: Optional[dict[str, str]] = None





