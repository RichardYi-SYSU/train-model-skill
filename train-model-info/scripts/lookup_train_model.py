#!/usr/bin/env python3
import json
import re
import sys
import urllib.error
import urllib.request


API_ROOT = "https://api.rail.re"
MODEL_RE = re.compile(r"^([A-Za-z0-9]+)\d+$")


def normalize_train_no(value):
    if value is None:
        return ""
    return re.sub(r"\s+", "", value).upper()


def fetch_train_records(train_no):
    url = f"{API_ROOT}/train/{train_no}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = resp.read().decode("utf-8", errors="replace")
    return json.loads(data)


def extract_models(records):
    models = []
    emu_examples = {}
    latest_date = None
    for item in records:
        emu_no = item.get("emu_no", "")
        match = MODEL_RE.match(emu_no)
        model = match.group(1) if match else emu_no
        if model and model not in models:
            models.append(model)
        if model and model not in emu_examples and emu_no:
            emu_examples[model] = emu_no
        date = item.get("date")
        if date and (latest_date is None or date > latest_date):
            latest_date = date
    return models, emu_examples, latest_date


def main(argv):
    if len(argv) < 2:
        print("Usage: lookup_train_model.py <TRAIN_NO>")
        return 2

    train_no = normalize_train_no(argv[1])
    if not train_no:
        print("Invalid train number input.")
        return 2

    try:
        records = fetch_train_records(train_no)
    except urllib.error.HTTPError as exc:
        print(f"Query failed: HTTP {exc.code}")
        return 3
    except urllib.error.URLError as exc:
        print(f"Query failed: {exc.reason}")
        return 3
    except json.JSONDecodeError:
        print("Query failed: invalid JSON response")
        return 3

    if not records:
        print(
            "No records found. Possible causes: train not recorded or API unavailable."
        )
        return 4

    models, examples, latest_date = extract_models(records)
    output = {
        "train_no": train_no,
        "models": models,
        "examples": examples,
        "latest_date": latest_date,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    if models:
        models_text = ", ".join(models)
        date_text = f" 数据时间: {latest_date}." if latest_date else ""
        print(f"{train_no} 车次近期使用的车型: {models_text}.{date_text}")
    else:
        print("No model extracted from records.")
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
