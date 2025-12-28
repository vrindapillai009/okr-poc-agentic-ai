# OKR POC – Agentic AI Webpage to PPT

## Overview
This POC demonstrates an agentic AI pipeline that:
- Scrapes webpage content
- Uses LLMs to generate slide structure
- Automatically creates a PowerPoint presentation

## Architecture
- Web Agent: Scrapes and analyzes webpage content
- Orchestrator Agent: Controls agent flow
- PPT Agent: Converts slide plan into PPT

## Tech Stack
- Python
- OpenAI API
- BeautifulSoup
- python-pptx

## How to Run
```bash
python Source/main.py
