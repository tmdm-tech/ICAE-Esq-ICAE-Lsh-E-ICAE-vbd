#!/usr/bin/env python3
"""Converte arquivos SVG/GeoJSON já versionados em PNG/GPKG e atlas PDF.

Não utiliza bancos restritos. A geometria é uma reprodução de API IBGE ainda
não homologada como a malha original de 2024, e não deve ser tratada como tal.
"""
from pathlib import Path
import hashlib
import json
import cairosvg
import geopandas as gpd
from pypdf import PdfReader, PdfWriter
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "ICAE-Esq" / "estudos-2026-12"
SRC_SVG = BASE / "mapas-svg"
SRC_GEOM = BASE / "geojson"
DST = BASE / "exportados"
PNG = DST / "png"
GPKG = DST / "gpkg"
for folder in (PNG, GPKG):
    folder.mkdir(parents=True, exist_ok=True)

pdfs = []
for svg in sorted(SRC_SVG.glob("*.svg")):
    png = PNG / (svg.stem + ".png")
    pdf = DST / ("_temp_" + svg.stem + ".pdf")
    cairosvg.svg2png(url=str(svg), write_to=str(png), output_width=1800)
    cairosvg.svg2pdf(url=str(svg), write_to=str(pdf))
    pdfs.append(pdf)

writer = PdfWriter()
for tmp in pdfs:
    writer.append(PdfReader(str(tmp)))
with (DST / "Atlas_ICAE_Esq_Mapas_Vetoriais.pdf").open("wb") as fh:
    writer.write(fh)
for tmp in pdfs:
    tmp.unlink()

for geofile in sorted(SRC_GEOM.glob("*.geojson")):
    layer = geofile.stem[:45]
    output = GPKG / (geofile.stem + ".gpkg")
    if output.exists():
        output.unlink()
    gdf = gpd.read_file(str(geofile))
    if gdf.crs is None:
        gdf = gdf.set_crs("EPSG:4326")
    gdf.to_file(output, driver="GPKG", layer=layer, index=False)

# Um pacote único para acesso aos binários públicos reconstruídos.
with ZipFile(DST / "Pacote_Cartografico_ICAE_Esq_2021_2024.zip", "w", compression=ZIP_DEFLATED, compresslevel=7) as bundle:
    for fp in sorted(DST.rglob("*")):
        if fp.is_file() and fp.suffix.lower() in {".png", ".gpkg", ".pdf"}:
            bundle.write(fp, arcname=str(fp.relative_to(DST)))

manifest = {
    "notice": "Exportações técnicas preliminares; contornos derivados de reprodução da API IBGE, não homologados como IBGE 2024. Arquivos reconstruídos a partir dos SVG/GeoJSON, não são os binários originais do relatório.",
    "files": []
}
for fp in sorted(DST.rglob("*")):
    if fp.is_file() and fp.name != "manifesto.json":
        manifest["files"].append({
            "path": str(fp.relative_to(BASE)),
            "bytes": fp.stat().st_size,
            "sha256": hashlib.sha256(fp.read_bytes()).hexdigest(),
        })
(DST / "manifesto.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
assert len(pdfs) == 15, "Atlas incompleto: esperados 15 mapas"
assert len(list(PNG.glob("*.png"))) == 15, "Exportação PNG incompleta"
assert len(list(GPKG.glob("*.gpkg"))) == 2, "GeoPackages ausentes"
assert (DST / "Pacote_Cartografico_ICAE_Esq_2021_2024.zip").stat().st_size > 10000, "ZIP inválido"
assert (DST / "Atlas_ICAE_Esq_Mapas_Vetoriais.pdf").stat().st_size > 10000, "PDF inválido"
print(f"Exportados {len(pdfs)} PNGs, {len(list(GPKG.glob('*.gpkg')))} GeoPackages e um PDF atlas.")
