import json, os

def test_files_exist():
    for f in ["app.py", "model.pkl", "metrics.json", "requirements.txt"]:
        assert os.path.exists(f), f"Missing {f}"

def test_metrics():
    with open("metrics.json") as f:
        m = json