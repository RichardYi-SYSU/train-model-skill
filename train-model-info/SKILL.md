---
name: train-model-info
description: Look up China railway trainset model info from a train number (车次) using rail.re data. Use when the user asks for 车型/车组/动车组型号 for a specific train number, or wants model info derived from车次, with clear failure feedback when no data is found or the API is unavailable.
---

# Train Model Info

## Overview

Return the trainset model(s) for a given train number by querying rail.re and extracting the model prefix from each trainset number. Provide a clear success list and a concise failure reason when data is missing or the request fails.

## Quick Workflow

1. Normalize the user input into a train number (trim spaces, uppercase, keep leading letters and digits).
2. Query the API: `GET https://api.rail.re/train/{TRAIN_NO}`.
3. If the response is empty, return a failure message with likely causes.
4. If results exist, extract trainset model from `emu_no` using `^([A-Za-z0-9]+)\d+$`, dedupe, and report.
5. Include a brief data timestamp note using the most recent `date` value.

## API Contract

- **Endpoint**: `https://api.rail.re/train/{TRAIN_NO}`
- **Success**: JSON array of objects with `emu_no`, `train_no`, `date`
- **Empty array**: treat as not recorded
- **Failure**: network/API error

## Response Format

- **Success**: list model(s) and optionally include representative trainset numbers.
- **Failure**: include reason and next action (check train number, retry later).

### Success example (natural language)

"G1 车次近期使用的车型: CR400BFS, CR400BFA。数据时间: 2026-02-12。"

### Failure example (natural language)

"未查询到 G9999 的车型信息。可能原因: 车次填写有误、该车次未收录、接口暂时不可用。"

## Script

Use `scripts/lookup_train_model.py` for deterministic lookup and parsing. It prints a JSON-like summary and a human-friendly message, and exits non-zero on failure.

## Resources

### scripts/
- `scripts/lookup_train_model.py`: Query rail.re and extract model prefixes from `emu_no`.
