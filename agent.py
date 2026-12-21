from openai import OpenAI
import os
from tools import TOOLS, TOOL_FUNCTIONS
from skills import skills_for_system_prompt
import json
import readline
from dotenv import load_dotenv

AI_MODEL = "gemini-3.5-flash-lite"
MAX_ITERATIONS = 15

# Tools that change things on your machine need your OK first.
NEEDS_PERMISSION = {"run_bash", "write_file"}

load_dotenv()

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=0,
    timeout=60,
)


def ask_permission(name, args):
    """Show the request and ask the user. Returns True if allowed."""
    print(f"\nThe agent wants to run {name}:")
    for key, value in args.items():
        print(f"  {key}: {value}")
    while True:
        answer = input("Allow? (y/n) ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


def run_tool(name, args):
    """Run one tool and always return a string, even when it fails.

    Error feedback: instead of crashing the agent, a failure becomes the
    tool result, so the model can read it and try something else.
    """
    func = TOOL_FUNCTIONS.get(name)
    if func is None:
        return f"Error: unknown tool '{name}'. Available tools: {', '.join(TOOL_FUNCTIONS)}"

    if name in NEEDS_PERMISSION and not ask_permission(name, args):
        return "Error: the user denied permission for this action. Do not retry it; ask the user or try another approach."

    try:
        return str(func(**args))
    except Exception as e:
        return f"Error: {type(e).__name__}: {e}"


def summarize_progress(messages):
    """Graceful stop: ask the model for a summary instead of just quitting."""
    messages.append({
        "role": "user",
        "content": (
            f"You have reached the limit of {MAX_ITERATIONS} steps. Do not call any more tools. "
            "In a few sentences, summarize what you have done so far and what still remains."
        ),
    })
    res = client.chat.completions.create(model=AI_MODEL, messages=messages)
    return f"[Stopped at {MAX_ITERATIONS} iterations]\n{res.choices[0].message.content}"


def run_agent(user_prompt):
    system_prompt = (
        "You are a coding assistant working in the current folder. "
        "Use the tools to look at files and run commands instead of guessing.\n\n"
        + skills_for_system_prompt()
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    for i in range(1, MAX_ITERATIONS + 1):
        res = client.chat.completions.create(
            model=AI_MODEL,
            tools=TOOLS,
            messages=messages,
        )
        msg = res.choices[0].message

        # No tool calls means the model is done: return its final answer
        if not msg.tool_calls:
            return msg.content

        # Add the assistant's tool-call message to the history.
        # model_dump keeps any extra fields Model needs back on the next turn.
        messages.append(msg.model_dump(exclude_none=True))

        # Run each requested tool and send its result back
        for call in msg.tool_calls:
            name = call.function.name
            try:
                args = json.loads(call.function.arguments or "{}")
            except json.JSONDecodeError as e:
                result = f"Error: your arguments were not valid JSON ({e}). Send them again as a JSON object."
            else:
                print(f"[iteration {i}] {name}({args})")
                result = run_tool(name, args)

            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result,
            })

    return summarize_progress(messages)


if __name__ == "__main__":
    prompt = input("What should the I do? ")
    print(run_agent(prompt))
