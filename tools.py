"""Built-in tools for mini-agent.

Each tool is two things:
  1. A plain Python function the harness runs. It always returns a string.
  2. A schema in TOOLS that the model sees. The model never runs anything;
     it only asks for a tool by name with JSON arguments.

Errors are not caught here on purpose: the agent loopcatches them and sends the error text back to the model as the tool result.
"""

import subprocess
from pathlib import Path

from skills import load_skill, LOAD_SKILL_TOOL

MAX_OUTPUT = 10_000  # characters; keeps huge files or logs from flooding the context


def _truncate(text: str) -> str:
    if len(text) <= MAX_OUTPUT:
        return text
    return text[:MAX_OUTPUT] + f"\n... [truncated, {len(text) - MAX_OUTPUT} more characters]"


def read_file(path: str) -> str:
    """Return the text content of a file."""
    return _truncate(Path(path).read_text())


def write_file(path: str, content: str) -> str:
    """Create or overwrite a file with the given content."""
    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content)
    return f"Wrote {len(content)} characters to {path}"


def list_dir(path: str = ".") -> str:
    """List the entries of a directory, marking folders with a trailing slash."""
    entries = sorted(Path(path).iterdir(), key=lambda p: (not p.is_dir(), p.name))
    lines = [p.name + ("/" if p.is_dir() else "") for p in entries]
    return "\n".join(lines) if lines else "(empty directory)"


def run_bash(command: str) -> str:
    """Run a shell command and return its exit code, stdout and stderr."""
    result = subprocess.run(
        command, shell=True, capture_output=True, text=True, timeout=60
    )
    output = f"exit code: {result.returncode}\n"
    if result.stdout:
        output += f"stdout:\n{result.stdout}"
    if result.stderr:
        output += f"stderr:\n{result.stderr}"
    return _truncate(output)


# Name -> function, so the loop can look up whatever the model asks for.
TOOL_FUNCTIONS = {
    "read_file": read_file,
    "write_file": write_file,
    "list_dir": list_dir,
    "run_bash": run_bash,
    "load_skill": load_skill,
}

# What the model sees, in OpenAI's tool format. The descriptions are prompts:
# they decide when and how the model uses each tool.
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file and return its full content. Use this before editing a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the file, relative to the current folder."}
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Create a file or completely overwrite an existing one. Always send the full new content, not just the changed part.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the file, relative to the current folder."},
                    "content": {"type": "string", "description": "The complete content to write."},
                },
                "required": ["path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_dir",
            "description": "List the files and folders in a directory. Folders end with '/'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Directory to list. Defaults to the current folder."}
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_bash",
            "description": "Run a shell command in the current folder, for example to run tests or search files. Returns the exit code, stdout and stderr. Times out after 60 seconds.",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "The shell command to run."}
                },
                "required": ["command"],
            },
        },
    },
    LOAD_SKILL_TOOL,
]
