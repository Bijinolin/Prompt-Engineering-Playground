"""CLI for the Prompt Engineering Playground (optional)."""
from common.prompt_utils import render_template
from common.prompts import PROMPT_DESCRIPTIONS, PROMPT_TEMPLATES


def main():
    print("=== Prompt Engineering Playground (CLI) ===\n")
    keys = list(PROMPT_TEMPLATES.keys())
    for i, k in enumerate(keys, 1):
        print(f"  {i}. {k} — {PROMPT_DESCRIPTIONS.get(k, '')}")
    print()
    while True:
        choice = input(f"Pattern (1–{len(keys)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(keys):
            break
        print("Invalid. Try again.")
    key = keys[int(choice) - 1]
    topic = input("Your topic: ").strip()
    if not topic:
        print("No topic entered.")
        return
    result = render_template(PROMPT_TEMPLATES[key], {"input": topic})
    if result.missing_fields:
        print("Missing fields:", result.missing_fields)
        return
    print("\n--- Generated prompt ---\n")
    print(result.prompt)
    print()


if __name__ == "__main__":
    main()
