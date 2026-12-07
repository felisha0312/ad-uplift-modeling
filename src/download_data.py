from pathlib import Path
import urllib.request
import pandas as pd

URL = "http://go.criteo.net/criteo-research-uplift-v2.1.csv.gz"
RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)
gz_path = Path(r"C:\criteo-data\criteo-uplift-v2.1.csv")

if not gz_path.exists():
    print("Downloading (~300 MB, may take a while)...")
    urllib.request.urlretrieve(URL, gz_path)

# Read in chunks so not all 14M rows will be loaded into memory at once
chunks = []
for i, chunk in enumerate(pd.read_csv(gz_path, chunksize=1_000_000)):
    chunks.append(chunk.sample(frac=0.10, random_state=i))
    print(f"chunk {i} done")

sample = pd.concat(chunks, ignore_index=True)
sample.to_parquet(RAW / "criteo_sample_10pct.parquet", index=False)
print(sample.shape)
print(sample.head())