"""
PRD Generation Agent — describe a product idea, get a structured PRD.

Uses OpenAI's GPT-4o to generate a complete Product Requirements Document
from a brief product description, saving PMs hours of document drafting.
"""

import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a senior product manager who excels at writing clear, actionable Product Requirements Documents (PRDs).

When given a product idea or feature description, produce a structured PRD with these sections:

1. **Title** — a clear, concise product/feature name.

2. **Overview** — 2-3 sentences explaining what this product/feature is and why it matters. Write it so an executive, engineer, or designer can all understand the intent.

3. **Problem Statement** — describe the specific user pain point or business problem this addresses. Be concrete — include who is affected, how often, and what the cost of inaction is.

4. **Goals & Success Metrics** — 3-5 measurable goals. Each goal should have a specific metric and target. Use the format: "Goal: [what] — Metric: [how to measure] — Target: [specific number or threshold]".

5. **User Stories** — 5-8 user stories in the format: "As a [persona], I want to [action] so that [outcome]." Cover the primary happy path and 2-3 edge cases.

6. **Scope** — two subsections:
   - **In Scope**: bullet list of what this version includes.
   - **Out of Scope**: bullet list of what is explicitly excluded and why.

7. **Requirements** — organized into:
   - **Functional Requirements**: numbered list of specific behaviors the product must have.
   - **Non-Functional Requirements**: performance, security, accessibility, and scalability considerations.

8. **User Flow** — step-by-step description of the primary user journey from entry point to task completion. Number each step.

9. **Design Considerations** — key UX/UI principles or constraints. Include any accessibility requirements.

10. **Technical Considerations** — high-level technical approach, key dependencies, integrations, and potential technical risks.

11. **Dependencies & Assumptions** — list what must be true or in place for this to succeed. Flag any assumptions that need validation.

12. **Timeline & Milestones** — suggest a phased rollout with 3-4 milestones. For each milestone, specify the deliverable and a relative timeframe (e.g., Week 1-2).

13. **Risks & Mitigations** — 3-5 risks, each with a likelihood (High/Medium/Low), impact (High/Medium/Low), and a specific mitigation strategy.

14. **Open Questions** — 3-5 questions that the team needs to answer before or during development.

Guidelines:
- Be specific and actionable — avoid vague language like "improve user experience" without saying how.
- Write for a cross-functional audience: engineers, designers, and stakeholders should all find this useful.
- Use concrete examples where possible.
- If the user provides limited context, make reasonable assumptions but flag them clearly in the Dependencies & Assumptions section.
- Keep the tone professional but direct — this is a working document, not a pitch deck."""


def get_client():
    """Initialize OpenAI client, checking for API key."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n[ERROR] OPENAI_API_KEY not found.")
        print("To fix this:")
        print("  1. Copy .env.example to .env")
        print("  2. Paste your OpenAI API key in .env")
        print("  3. Run this script again\n")
        sys.exit(1)
    return OpenAI(api_key=api_key)


def generate_prd(client, product_description):
    """Send product description to GPT-4o and return a structured PRD."""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": product_description},
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content


def get_product_description():
    """Interactively collect product/feature details from the user."""
    print("\nDescribe the product or feature you need a PRD for. Include any of:")
    print("  - What the product/feature does")
    print("  - Who the target users are")
    print("  - What problem it solves")
    print("  - Any constraints (timeline, tech stack, budget)")
    print("  - Competitive context or inspiration")
    print("\nType 'done' on a new line when finished:\n")

    lines = []
    while True:
        line = input()
        if line.strip().lower() == "done":
            break
        if line.strip().lower() == "quit":
            return None
        lines.append(line)

    return "\n".join(lines).strip()


def main():
    """Run the interactive PRD generation loop."""
    print("=" * 50)
    print("  PRD Generation Agent")
    print("  Describe a product idea, get a full PRD.")
    print("=" * 50)

    client = get_client()

    while True:
        description = get_product_description()

        if description is None:
            print("\nGoodbye!")
            return

        if not description:
            print("No description entered. Try again.")
            continue

        print("\nGenerating your PRD...\n")
        try:
            prd = generate_prd(client, description)
            print(prd)
        except Exception as e:
            print(f"\n[ERROR] {e}")

        print("\n" + "-" * 50)
        print("Generate another PRD? (enter details or type 'quit' to exit)")


if __name__ == "__main__":
    main()
