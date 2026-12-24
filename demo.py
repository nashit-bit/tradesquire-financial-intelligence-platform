"""Run the offline legacy geometry illustration on fictional cases."""
import json
from pathlib import Path
from legacy_geometry import evaluate_setup


def main():
    source = Path(__file__).resolve().parent / "examples" / "synthetic_cases.json"
    cases = json.loads(source.read_text(encoding="utf-8"))
    output = []
    for fixture in cases:
        name = fixture["case"]
        inputs = {key: value for key, value in fixture.items() if key != "case"}
        output.append({"case": name, **evaluate_setup(**inputs)})
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
