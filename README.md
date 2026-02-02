# Poker Bot (Sandbox-Only)

This repository contains a research-only, thesis-grade poker bot system for 6-max No-Limit Texas Hold’em (NLHE) cash games. It is **sandbox-only**: no real-money play, no automation of live services, and no exploit guidance.

## Key Features (Planned)
- NLHE engine with empty seats, sit-outs, join/leave between hands
- Discrete action abstraction for tractable decision making
- Baseline agents and reproducible evaluation (bb/100 + CI)
- PHH dataset ingestion and imitation pretraining
- League-based self-play fine-tuning
- JSONL replay logging with redacted export

## Tooling
- Python 3.11+
- ruff, mypy, pytest
- pre-commit
- GitHub Actions CI
- uv for fast, reproducible environments

## Quickstart (Milestone 1)
```bash
uv sync --all-extras
uv run pokerbot --help
```

## Ethics & Scope
This project is for offline research only. It must not connect to, automate, or interact with real-money poker sites or live online services.

## Dataset (Planned)
Pretraining uses the PHH poker hand history dataset (University of Toronto CPRG). Full citations will be added when ingestion is implemented.
