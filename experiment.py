"""Are the paper's agent-issue keywords (Table VI) specific to one framework?"""
import os
import re
import sys
import time

import pandas as pd
import requests

REPOS = ["microsoft/semantic-kernel", "microsoft/autogen", "deepset-ai/haystack"]
KEYWORDS = ["kernel", "planner", "azureaiagent", "handlebar", "groupchat", "orchestration"]
PER_REPO = 300  # most recent matching issues per repository

session = requests.Session()
session.headers["Accept"] = "application/vnd.github+json"
if os.getenv("GITHUB_TOKEN"):
    session.headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"


def fetch(repo):
    """Closed issues that mention 'agent' in the title."""
    url = "https://api.github.com/search/issues"
    params = {
        "q": f"repo:{repo} is:issue is:closed agent in:title created:<2025-08-01",
        "sort": "created",
        "order": "desc",
        "per_page": 100,
    }
    rows = []
    while url and len(rows) < PER_REPO:
        r = session.get(url, params=params, timeout=30)
        if r.status_code != 200:
            sys.exit(f"GitHub error {r.status_code} for {repo}: {r.text[:300]}")
        for item in r.json()["items"]:
            rows.append({
                "repo": repo,
                "number": item["number"],
                "created": item["created_at"],
                "title": item["title"],
                "body": item["body"] or "",
                "url": item["html_url"],
            })
        url = r.links.get("next", {}).get("url")
        params = None  # the "next" link already contains the query
        time.sleep(2 if "Authorization" in session.headers else 7)
    return rows[:PER_REPO]


df = pd.DataFrame([row for repo in REPOS for row in fetch(repo)])
df.to_csv("issues.csv", index=False)

text = (df["title"] + " " + df["body"]).str.lower()
for word in KEYWORDS:
    df[word] = text.str.contains(re.escape(word))

result = (df.groupby("repo")[KEYWORDS].mean() * 100).round(1).T
print("Issues collected per repository:")
print(df["repo"].value_counts().to_string())
print("\n% of issues containing each keyword:")
print(result.to_string())
result.to_csv("keyword_share.csv")
