

import datetime
from search import search_web

_SITES = {
    "youtube": "https://youtube.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "google": "https://google.com",
    "wikipedia": "https://wikipedia.org",
}

_SEARCH_TRIGGERS = ("search for ", "search ", "google ", "look up ", "look up for ")
_INFO_TRIGGERS = ("what is ", "what are ", "who is ", "who was ", "tell me about ")


def _strip_trigger(command: str, triggers: tuple) -> str:
    lower = command.lower()
    for trig in triggers:
        if lower.startswith(trig):
            return command[len(trig):].strip()
    return command


def handle_command(command: str) -> dict:
    lower = command.lower().strip()

    if "time" in lower and "what" in lower:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return {"reply": f"It's {now}.", "url": None}

    if "date" in lower and ("what" in lower or "today" in lower):
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return {"reply": f"Today is {today}.", "url": None}

    if lower.startswith("open "):
        site = lower[len("open "):].strip()
        url = _SITES.get(site)
        if url:
            return {"reply": f"Opening {site}.", "url": url}
        summary, url = search_web(site)
        reply = summary if summary else f"I couldn't find a shortcut for {site}, here are search results."
        return {"reply": reply, "url": url}

    if lower.startswith(_SEARCH_TRIGGERS):
        query = _strip_trigger(command, _SEARCH_TRIGGERS)
        summary, url = search_web(query)
        reply = summary if summary else f"Here's what I found for {query}."
        return {"reply": reply, "url": url}

    if lower.startswith(_INFO_TRIGGERS):
        query = _strip_trigger(command, _INFO_TRIGGERS)
        summary, url = search_web(query)
        reply = summary if summary else f"I've opened search results for {query}."
        return {"reply": reply, "url": url}

    # Fallback: treat anything else as a search query
    summary, url = search_web(command)
    reply = summary if summary else f"Here's what I found for {command}."
    return {"reply": reply, "url": url}
