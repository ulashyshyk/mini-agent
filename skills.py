"""Skill system for mini-agent: progressive disclosure.

- Always in context: each skill's name and one-line description (cheap).
- Loaded on demand: the full SKILL.md, only when the model calls load_skill.

A skill is a folder skills/<name>/ with a SKILL.md that starts with
frontmatter between two '---' lines, followed by the instructions.
"""

from pathlib import Path

SKILLS_DIR = Path(__file__).parent / "skills"


def _parse_frontmatter(text: str) -> dict:
    """Read 'key: value' lines between the opening and closing '---'."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    meta = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta


def load_skill_index() -> list[dict]:
    """Return name and description of every skill. Reads only the frontmatter."""
    index = []
    for skill_file in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        meta = _parse_frontmatter(skill_file.read_text())
        name = meta.get("name", skill_file.parent.name)
        description = meta.get("description", "")
        index.append({"name": name, "description": description, "path": skill_file})
    return index


def skills_for_system_prompt() -> str:
    """The short skill list that goes into the system prompt on every request."""
    index = load_skill_index()
    if not index:
        return ""
    lines = [f"- {s['name']}: {s['description']}" for s in index]
    return (
        "You have these skills. Each is a set of instructions for one kind of task.\n"
        + "\n".join(lines)
        + "\nWhen a task matches a skill's description, call load_skill(name) first "
        "and follow its instructions. Do not load skills that don't apply."
    )


def load_skill(name: str) -> str:
    """Return the full SKILL.md of one skill."""
    for skill in load_skill_index():
        if skill["name"] == name:
            print(f"[skill] loaded {name}")
            return skill["path"].read_text()
    available = ", ".join(s["name"] for s in load_skill_index())
    return f"Error: no skill named '{name}'. Available skills: {available}"


LOAD_SKILL_TOOL = {
    "type": "function",
    "function": {
        "name": "load_skill",
        "description": "Load the full instructions of a skill by name. Call this before starting a task that matches one of the skills listed in the system prompt.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "The skill's name, exactly as listed."}
            },
            "required": ["name"],
        },
    },
}
