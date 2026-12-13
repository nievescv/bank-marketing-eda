"""Descarga el dataset Bank Marketing (UCI, id 222) y deja el CSV en data/raw/."""
from pathlib import Path
import io
import zipfile
import urllib.request

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
URL = "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip"
DESTINO = RAW / "bank_marketing.zip"

if not DESTINO.exists():
    print("Descargando", URL)
    urllib.request.urlretrieve(URL, DESTINO)

with zipfile.ZipFile(DESTINO) as z:
    z.extractall(RAW)

# el zip contiene bank-additional.zip, que a su vez contiene el CSV
extra = RAW / "bank-additional.zip"
if extra.exists():
    with zipfile.ZipFile(extra) as z:
        z.extractall(RAW / "bank-additional")

csv = RAW / "bank-additional" / "bank-additional" / "bank-additional-full.csv"
print("Listo:", csv, "->", csv.exists())
