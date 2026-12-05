# Mas-experiment

A small follow-up experiment to the paper _A Large-Scale Study on the Development and Issues of Multi-Agent AI Systems_. It checks whether the paper's agent-issue keywords are specific to one framework, using closed GitHub issues from three repositories.

## What it does

1. `experiment.py` collects the 300 most recent closed issues with "agent" in the title from each of `microsoft/semantic-kernel`, `microsoft/autogen` and `deepset-ai/haystack` (65 for Haystack), then computes the percentage of issues that contain each keyword. A second run is limited to issues created before 2025-08-01.
2. `review.py` draws a random sample of up to 10 matches for two keywords (`azureaiagent` in Semantic Kernel, `groupchat` in AutoGen) and writes them to `review.csv`. The `verdict` column is filled in by hand as `relevant`, `incidental` or `unclear`.

## Results

Percentage of collected issues containing each keyword (`keyword_share.csv`):

| keyword       | haystack | autogen | semantic-kernel |
| ------------- | -------- | ------- | --------------- |
| kernel        | 0.0      | 1.0     | 56.3            |
| planner       | 0.0      | 1.3     | 1.3             |
| azureaiagent  | 0.0      | 0.0     | 8.3             |
| handlebar     | 0.0      | 0.0     | 1.0             |
| groupchat     | 0.0      | 21.0    | 5.7             |
| orchestration | 0.0      | 0.3     | 5.3             |

Manual check of 10 sampled matches per keyword (`review.csv`):

- `azureaiagent` (Semantic Kernel): 9 relevant, 1 incidental
- `groupchat` (AutoGen): 5 relevant, 2 incidental, 3 unclear

## Limitations

- Keyword matching is noisy. Only 5 of 10 sampled group-chat matches were clearly about group chat, so the 21.0% figure likely overstates the real rate.
- The sample is the 300 most recent matching issues per repository, not a random sample of all issues.
- Manual labels were made by one person and were not double-checked.

## Files

- `experiment.py`: data collection and keyword shares
- `review.py`: samples matches for manual labelling (**running it overwrites `review.csv`**)
- `keyword_share.csv`, `keyword_share_all_dates.csv`: keyword percentages
- `review.csv`: sampled issues with manual verdicts
- `issues.csv`, `issues_all_dates.csv`: raw collected issues (not committed, see `.gitignore`)

## Run it

```bash
git clone https://github.com/Frankenstein489/Mas-experiment
cd Mas-experiment
python3 -m venv venv && source venv/bin/activate
pip install pandas requests
export GITHUB_TOKEN=your_token   # optional, raises the API rate limit
python experiment.py
python review.py
```
