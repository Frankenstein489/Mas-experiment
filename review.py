"""Show a random sample of keyword matches for manual checking."""
import pandas as pd

CHECKS = [("microsoft/semantic-kernel", "azureaiagent"),
          ("microsoft/autogen", "groupchat")]

df = pd.read_csv("issues.csv").fillna("")
rows = []

for repo, word in CHECKS:
    text = df["title"] + " " + df["body"]
    matches = df[(df["repo"] == repo) & text.str.lower().str.contains(word)]
    sample = matches.sample(min(10, len(matches)), random_state=1)

    for _, issue in sample.iterrows():
        full = issue["title"] + " " + issue["body"]
        i = full.lower().find(word)
        snippet = " ".join(full[max(0, i - 150): i + 200].split())
        rows.append({"keyword": word, "url": issue["url"], "verdict": ""})

        print(f"\n[{len(rows)}] {word} | {issue['title']}")
        print(issue["url"])
        print("...", snippet, "...")

pd.DataFrame(rows).to_csv("review.csv", index=False)
print(f"\nSaved {len(rows)} issues to review.csv")
