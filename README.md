# PRD Generation Agent

## Problem

Writing a solid PRD takes 2-4 hours — gathering context, structuring sections, anticipating edge cases, and making it readable for engineers, designers, and stakeholders. Most PMs either skip the PRD (and pay for it later in misalignment) or spend half a day drafting one that still needs multiple rounds of revision.

## Solution

A CLI tool that takes a brief product or feature description and generates a complete, structured PRD in seconds. The output covers all 14 standard PRD sections — from problem statement and user stories to risks, milestones, and open questions — so you can start with a strong draft instead of a blank page.

## Demo

**Input:**
```
A browser extension that highlights and saves key quotes from articles.
Target users are researchers and students. Should sync across devices.
done
```

**Output:**
```
## Title
QuoteSnap — Browser Extension for Highlighting & Saving Article Quotes

## Overview
QuoteSnap is a browser extension that lets researchers and students highlight
key quotes from web articles and save them to a synced personal library...

## Problem Statement
Researchers and students spend 3-5 hours daily reading online articles...

## Goals & Success Metrics
Goal: Increase quote capture rate — Metric: Quotes saved per session — Target: 5+ per session
...

[Full 14-section PRD output]
```

## How to Use

### Prerequisites
- Python 3.8+
- An OpenAI API key ([get one here](https://platform.openai.com/api-keys))

### Setup
```bash
cd prd-generation-agent
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
```

### Run
```bash
python prd_agent.py
```

Describe your product idea, type `done`, and get a full PRD. Type `quit` to exit.

## How It Works

1. You describe a product or feature in free text
2. The agent sends your description to GPT-4o with a detailed system prompt defining all 14 PRD sections
3. GPT-4o generates a structured PRD tailored to your input
4. The PRD is displayed in the terminal — copy it into your preferred doc tool

## Tech Stack

- **Python** — simple, readable, fast to build
- **OpenAI GPT-4o** — best quality for structured, nuanced document generation
- **python-dotenv** — secure API key management

## Tradeoffs and Decisions

| Decision | Why |
|----------|-----|
| **CLI over web app** | Speed to build and run. PMs can pipe output to files or clipboard. |
| **GPT-4o over GPT-4o-mini** | PRDs need nuance — understanding edge cases, writing for multiple audiences, and making reasonable assumptions. Quality matters more than cost here. |
| **Temperature 0.7** | Balances creativity (user stories, risk identification) with structure (consistent formatting, logical flow). |
| **14 sections, not 6** | A PRD that skips scope, risks, or open questions creates more work downstream. Comprehensive output saves revision cycles. |
| **Free-text input over forms** | PMs describe features differently each time. Structured forms constrain thinking; free text lets you dump context naturally. |
| **Single file architecture** | One file to read, run, and modify. No framework overhead for a focused tool. |

## What I Learned

- **System prompt specificity drives output quality.** Vague instructions like "write a PRD" produce generic output. Defining exact section formats (e.g., "Goal: [what] — Metric: [how] — Target: [number]") dramatically improves usefulness.
- **The "Out of Scope" section is where alignment happens.** Most PRD templates focus on what to build. Explicitly stating what's excluded prevents scope creep and sets expectations with stakeholders.
- **Flagging assumptions is more valuable than making them silently.** The agent explicitly calls out where it's guessing — this turns the PRD from a "finished document" into a "conversation starter," which is what early-stage PRDs should be.

## Next Steps

- [ ] Add export to Markdown file with timestamped filename
- [ ] Support follow-up prompts to refine specific sections
- [ ] Add option to specify PRD depth (lightweight vs. comprehensive)
- [ ] Integrate with Notion or Google Docs API for direct export
- [ ] Support multiple PRD templates (feature, platform, integration)

## Built With

Built with [Claude Code](https://claude.ai) as part of the [PM GitHub Starter Kit](https://github.com/mohit3647/pm-github-starter-kit).
