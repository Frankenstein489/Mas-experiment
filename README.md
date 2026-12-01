# Are agent-issue keywords framework-specific?

Checks whether the keywords from Table VI of the paper (kernel, planner,
azureaiagent, handlebar, groupchat, orchestration) are specific to one
framework, by measuring how often each appears in closed issues from:

- microsoft/semantic-kernel
- microsoft/autogen
- deepset-ai/haystack

## How it works

`experiment.py` fetches the 300 most recent closed issues per repo that have
"agent" in the title (created before 2025-08-01), then computes the % of issues containing each keyword.

`review.py` prints a random sample of keyword matches so you can manually check them, and saves them to `review.csv` for your verdicts.

## Files

| File | Description |

| `experiment.py` | Fetches issues and computes keyword shares |

| `review.py` | Samples matches for manual checking |

| `keyword_share.csv` | Results: % of issues per keyword per repo |

| `keyword_share_all_dates.csv` | Same results without the date cutoff |

| `review.csv` | Manual review verdicts |

`issues.csv` and `issues_all_dates.csv` (raw scraped data) are not included.
Run `experiment.py` to regenerate `issues.csv`.

## Setup

```
pip install -r requirements.txt
export GITHUB_TOKEN=your_token   # optional, but much faster
python experiment.py
python review.py

```

Without a token, the script waits 7 seconds between requests to respect GitHub's rate limits.

## Note

GitHub search results change over time, so rerunning may give slightly different numbers than the committed CSVs.
