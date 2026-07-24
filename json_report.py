import json

def write_json_report(page_data, filename="report.json"):
    sorted_dicts = sorted(page_data.values(), key=lambda page: page["url"])
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(sorted_dicts, f, indent=2)