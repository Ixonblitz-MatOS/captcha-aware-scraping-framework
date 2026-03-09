# CAPTCHA-Aware Scraping Framework

## Purpose
Demonstrates resilient scraper design for automation environments that may trigger challenge pages, interruptions, or anti-bot friction.

## Design Highlights
- Challenge detection abstraction (`detector.py`)
- Provider-agnostic solver interface (`BaseCaptchaSolver`)
- Config-driven retry state machine (`retry.py`)
- Evidence capture hooks (challenge HTML/screenshot placeholders)
- Proxy hook model for deployment-specific routing

## Example Flow
```mermaid
flowchart TD
  A[Start Workflow] --> B[Fetch Target Page]
  B --> C{"Challenge Detected?"}
  C -- No --> D[Extract Data]
  D --> E[Success]
  C -- Yes --> F[Classify Challenge]
  F --> G[Send to Solver]
  G --> H{"Token Returned?"}
  H -- Yes --> I[Resume Workflow]
  I --> B
  H -- No --> J[Retry Controller]
  J --> K{"Attempts Remaining?"}
  K -- Yes --> B
  K -- No --> L[Fail Cleanly + Save Evidence]
```

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

## Usage
```bash
python -m src.main --simulate-challenge
python -m src.main --target-url https://example.com
```

## Folder Structure
```text
captcha-aware-scraping-framework/
+-- README.md
+-- requirements.txt
+-- .env.example
+-- logs/
+-- screenshots/
+-- src/
¦   +-- main.py
¦   +-- detector.py
¦   +-- solver.py
¦   +-- workflow.py
¦   +-- proxies.py
¦   +-- retry.py
¦   +-- models.py
+-- tests/
+-- demo/
```

## Limitations / Assumptions
- This project demonstrates architecture and resilience, not unauthorized bypass behavior.
- Third-party solver integration is intentionally stubbed.

## Freelance Use Cases
- E-commerce competitor monitoring with interruption handling
- Interrupted directory extraction workflows
- Human-in-the-loop challenge routing pipelines

## What I Would Customize For a Client
- Actual solver provider integration
- Target-specific challenge signatures
- Manual review webhooks
- Queue/backoff rules and evidence retention

## Production Improvements
- Proxy rotation and fingerprinting controls
- Queue worker integration
- Alerting/notification channels
- Persistent run-state checkpoints
