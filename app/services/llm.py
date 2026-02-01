import os
from openai import OpenAI, OpenAIError


def generate_guidance(context: dict) -> str:
    """
    Attempts to generate AI-based guidance.
    Falls back to deterministic rule-based guidance if OpenAI fails
    (quota, billing, network, etc).
    """

    api_key = os.getenv("OPENAI_API_KEY")

    # ---------- HARD FALLBACK IF NO KEY ----------
    if not api_key:
        return _rule_based_guidance(context)

    try:
        client = OpenAI(api_key=api_key)

        prompt = f"""
You are a senior project manager assistant.

Today's context:
- Date: {context['date']}
- Number of events: {context['event_count']}
- Cognitive load score: {context['total_weight']}
- Overloaded: {context['overloaded']}

Give concise, direct guidance.
Be practical, slightly blunt, and protective of personal time.
"""

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a pragmatic scheduling foreman.",
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            temperature=0.3,
        )

        return response.choices[0].message.content.strip()

    except OpenAIError:
        # ---------- SOFT FALLBACK ----------
        return _rule_based_guidance(context)


def _rule_based_guidance(context: dict) -> str:
    """
    Deterministic, zero-dependency guidance.
    This is the 'foreman without a megaphone'.
    """

    if context["overloaded"]:
        return (
            "Today is overloaded. Meetings are stacking and cognitive load is high. "
            "Protect family time, avoid context switching, and push deep work "
            "to a quieter window. This is a boundary day, not a productivity failure."
        )

    if context["event_count"] == 0:
        return (
            "Clear calendar today. This is prime deep-work time. "
            "Handle the mentally heavy stuff early and preserve momentum."
        )

    return (
        "Today looks manageable. You have some meetings, but enough space "
        "to do real work. Be intentional and don’t let small tasks sprawl."
    )
