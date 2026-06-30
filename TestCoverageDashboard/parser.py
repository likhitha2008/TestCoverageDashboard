import json

def get_coverage_data():
    with open("coverage.json") as f:
        data = json.load(f)

    files = []
    coverage = []

    for file, info in data["files"].items():
        files.append(file)
        coverage.append(info["summary"]["percent_covered"])

    return files, coverage