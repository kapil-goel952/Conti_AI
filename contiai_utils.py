"""Small, dependency-free helpers for ContiAI conversation handling."""
from __future__ import annotations

from typing import Any


def build_api_history(
    messages: list[dict[str, Any]],
    prompt: str,
    max_messages: int = 20,
) -> list[dict[str, str]]:
    """Return a bounded, API-safe conversation ending with the new user prompt."""
    history: list[dict[str, str]] = []
    for message in messages:
        role = message.get("role")
        content = message.get("content")
        if role in {"user", "assistant"} and isinstance(content, str) and content.strip():
            history.append({"role": role, "content": content})
    if max_messages < 0:
        raise ValueError("max_messages must be zero or greater")
    recent_history = history[-max_messages:] if max_messages else []
    return recent_history + [{"role": "user", "content": prompt.strip()}]


def count_user_messages(messages: list[dict[str, Any]]) -> int:
    """Count user turns, rather than assuming messages always form perfect pairs."""
    return sum(1 for item in messages if item.get("role") == "user")


def format_transcript_markdown(messages: list[dict[str, Any]]) -> str:
    """Format a session transcript as readable Markdown."""
    labels = {"user": "You", "assistant": "ContiAI"}
    sections = ["# ContiAI conversation", ""]
    for item in messages:
        role = item.get("role")
        content = item.get("content")
        if role in labels and isinstance(content, str) and content.strip():
            sections.extend([f"## {labels[role]}", "", content.strip(), ""])
    return "\n".join(sections).rstrip() + "\n"
