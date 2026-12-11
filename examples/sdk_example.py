"""Pennsylvania Attorneys scraper API: DataGuru Python SDK example.

Runs DataGuru's Pennsylvania Attorneys APIs and prints the JSON they return:
  - Pennsylvania Attorneys: $0.001 per record returned ($1.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py pennsylvania-attorneys
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def pennsylvania_attorneys(dg):
    """Pennsylvania Attorneys: Search every attorney registered in Pennsylvania by attorney ID, name, employer, city, county, ZIP or status. Returns admission date, registration status, employer, address, phone, disciplinary district and whether public discipline exists. Refreshed weekly from the Disciplinary Board's attorney register."""
    return dg.call(
        "pennsylvania-attorneys",
        city="Philadelphia",
        page_size=5,
    )


EXAMPLES = {
    "pennsylvania-attorneys": pennsylvania_attorneys,
}
DEFAULT = ['pennsylvania-attorneys']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
