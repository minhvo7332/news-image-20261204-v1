#!/usr/bin/env python3
"""Ask Superbot to fact-check the 4 Dec 2026 news front page.

Reads the Bearer token from ~/.superbot/credentials (never prints it),
sends the judge criteria + the full story list in the intent (Superbot
cannot fetch make.fun URLs, so no URL is given), saves the answer JSON.
"""
import json
import os
import urllib.parse
import urllib.request

HOME = os.path.expanduser("~")
WORK = os.path.join(HOME, "workspace/makefun/news-image-20261204")

with open(os.path.join(HOME, ".superbot/credentials")) as fh:
    creds = json.load(fh)
token = creds["access_token"]

with open(os.path.join(WORK, "stories.md")) as fh:
    stories = fh.read()

intent = (
    "Fact-check this one-day world-news front page for Friday 4 December 2026. "
    "You are a careful picture editor. The judge for this page (z-ai/glm-5.3-flash) "
    "weighs, most important first: (1) it is one day's news and names that day: "
    "specific events of that day, recognisable, and the date; an image about a day "
    "before 13 Nov 2026, or showing as its day's news events that happened before "
    "that date, loses; (2) selection and breadth across regions and fields; "
    "(3) it reads: a viewer who missed the day can tell what happened, nothing "
    "self-contradictory, implausible or false; (4) faithful, no hype, no speculation "
    "as fact; (5) craft: legible at about 300px, no garbled text. "
    "Check EVERY story below: did it happen, or was it first reported, on Friday "
    "4 December 2026? Flag any story that actually happened on another date, any "
    "wrong number, place or name, and any marker placed on the wrong location. "
    "For each problem give the story number, what is wrong, and the correction. "
    "Also give an overall score out of 100 and a one-line verdict. "
    "The page holds 33 stories (3 leads + 20 grid + 10 ticker) and an 8-marker "
    "world map. Story list:\n\n" + stories
)

url = "https://superbot.gg/answer?intent=" + urllib.parse.quote(intent)
req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token})
with urllib.request.urlopen(req, timeout=300) as resp:
    body = resp.read().decode("utf-8")

out = os.path.join(WORK, "superbot-review.json")
with open(out, "w") as fh:
    fh.write(body)
print("saved", out, len(body), "bytes")
