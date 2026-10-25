"""Download the current DineSafe CSV into data/raw/ with the download date in the name."""
import datetime
import pathlib
import urllib.request

URL = (
    "https://ckan0.cf.opendata.inter.prod-toronto.ca/dataset/"
    "b6b4f3fb-2e2c-47e7-931d-b87d22806948/resource/"
    "af0f5b8a-4b73-4a50-8781-65e949792b40/download/dinesafe.csv"
)
RAW = pathlib.Path(__file__).resolve().parents[1] / "data" / "raw"


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    out = RAW / f"dinesafe_{datetime.date.today().isoformat()}.csv"
    urllib.request.urlretrieve(URL, out)
    print(f"saved {out} ({out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
