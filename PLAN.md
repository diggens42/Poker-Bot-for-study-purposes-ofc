# PLAN

## Scope
This project is a sandbox-only, thesis-grade 6-max No-Limit Texas Hold’em (NLHE) poker bot system. It includes a simulator, action abstraction, baseline agents, training (PHH pretraining + league self-play), evaluation, and replay logging. No real-money or live-site interaction is allowed.

## Assumptions
- Research-only, offline simulation.
- Python 3.11+ with strict typing and reproducible tooling.
- CLI-first; no UI in this phase.
- Deterministic seeds for reproducibility.

## Architecture (High-Level)
- Engine: NLHE rules, betting, seats, pots, rake, hand evaluation.
- Abstractions: discrete action set + mapping.
- Agents: baseline agents + learned policy.
- Data: PHH ingestion, normalization, dataset creation.
- Training: imitation pretraining + league self-play.
- Evaluation: match runner, bb/100 + bootstrap CI.
- Replays: JSONL logging + redacted export + transcript rendering.

## Milestones
1) Scaffold + tooling + CLI skeleton.
2) Engine MVP + tests.
3) Action abstraction + mapping + tests.
4) Replay logging + transcript CLI.
5) Baselines + evaluation metrics.
6) PHH ingestion + pretraining pipeline.
7) League self-play fine-tuning.
8) Docs & polish.
