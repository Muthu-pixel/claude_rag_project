import shutil
import subprocess
from pathlib import Path

from rag_app.core.config import settings


def find_claude() -> str:
    on_path = shutil.which(settings.claude_command)
    if on_path:
        return on_path
    bundled = sorted(
        Path.home().glob(
            ".vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude.exe"
        )
    )
    if bundled:
        return str(bundled[-1])
    raise FileNotFoundError("claude executable not found")


def ask_llm(prompt: str, context: str) -> str:
    result = subprocess.run(
        [find_claude(), "-p", "--tools", "", "--strict-mcp-config", "--system-prompt", prompt],
        input=context,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.strip()