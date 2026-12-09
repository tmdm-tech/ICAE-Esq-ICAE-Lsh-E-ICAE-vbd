#!/usr/bin/env python3
"""Reexecuta Moran Local municipal do ICAE-Esq com referência estadual.

Não contém dados; requer matriz municipal homologada e malha geográfica oficial.
Exemplo:
python moran_local_referencia_estadual.py --municipios PE_Municipios_2024.gpkg \
  --dados ICAE_2021_2024_municipal.csv --codigo CD_MUN \
  --indicador ICAE_MEDIO_2021_2024 --saida saida/
Verifique que os valores são da mesma fórmula. Não misture versões do índice.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
from libpysal.weights import KNN
from esda.moran import Moran_Local
from statsmodels.stats.multitest import multipletests

ROTULOS = {1:"Alto-Alto", 2:"Baixo-Alto", 3:"Baixo-Baixo", 4:"Alto-Baixo"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipios", required=True, help="Malha municipal oficial, GPKG ou SHP")
    ap.add_argument("--dados", required=True, help="CSV com um registro por município")
    ap.add_argument("--codigo", default="CD_MUN", help="Chave em ambas as bases")
    ap.add_argument("--indicador", default="ICAE_MEDIO_2021_2024")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--sep", default=";")
    ap.add_argument("--decimal", default=",")
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--permutacoes", type=int, default=4999)
    ap.add_argument("--seed", type=int, default=20261209)
    a = ap.parse_args()
    out = Path(a.saida); out.mkdir(parents=True, exist_ok=True)

    municipios = gpd.read_file(a.municipios)
    if municipios.crs is None:
        raise ValueError("Malha sem CRS; confira o sistema de referência oficial.")
    dados = pd.read_csv(a.dados, sep=a.sep, decimal=a.decimal,
                        encoding="utf-8-sig", dtype={a.codigo:str})
    if a.codigo not in municipios or a.codigo not in dados:
        raise ValueError("Informe o mesmo código IBGE nas duas bases.")
    if a.indicador not in dados:
        raise ValueError("Coluna ICAE ausente.")
    if dados[a.codigo].duplicated().any():
        raise ValueError("Há municípios repetidos na matriz.")
    if municipios[a.codigo].duplicated().any():
        raise ValueError("Há geometria municipal repetida.")
    for tab in (municipios,dados):
        tab[a.codigo] = tab[a.codigo].astype(str).str.replace(r"\.0$","",regex=True).str.zfill(7)

    # Exigir quatro anos quando há coluna operacional de completude.
    if "STATUS_QUADRIENIO" in dados.columns:
        dados.loc[dados["STATUS_QUADRIENIO"].astype(str) != "4_ANOS", a.indicador] = np.nan
    for tab in (municipios,dados):
        if tab[a.codigo].duplicated().any():
            raise ValueError("Há códigos municipais duplicados após padronização.")
    painel = municipios.merge(dados[[a.codigo,a.indicador]], how="left", on=a.codigo,
                             validate="one_to_one")
    painel[a.indicador] = pd.to_numeric(painel[a.indicador], errors="coerce")
    elegiveis = painel[painel[a.indicador].notna()].copy()
    if len(elegiveis) <= a.k: raise ValueError("Poucas unidades válidas.")
    if len(elegiveis) != 168:
        print(f"ATENÇÃO: {len(elegiveis)} municípios elegíveis; as análises anteriores usaram 168. Confira os dados e anos.")
    if (elegiveis[a.indicador].max() == elegiveis[a.indicador].min()):
        raise ValueError("Indicador constante, Moran indefinido.")

    # Distâncias métricas calculadas após projeção de todos os municípios.
    xy = elegiveis.to_crs(5880).geometry.centroid
    coords = np.column_stack([xy.x.to_numpy(), xy.y.to_numpy()])
    pesos = KNN.from_array(coords, k=a.k); pesos.transform = "r"
    y = elegiveis[a.indicador].to_numpy(dtype=float)
    lisa = Moran_Local(y, pesos, permutations=a.permutacoes,
                       keep_simulations=True, seed=a.seed)

    # p bilateral empírico, centrado na distribuição condicional simulada.
    sims = np.asarray(lisa.sim)
    if sims.shape == (len(elegiveis), a.permutacoes): sims = sims.T
    if sims.shape != (a.permutacoes,len(elegiveis)):
        raise ValueError("Forma inesperada da matriz de permutações.")
    centro = sims.mean(axis=0)
    p = (1 + np.sum(np.abs(sims-centro) >= np.abs(lisa.Is-centro), axis=0)) / (a.permutacoes+1)
    rejeita, q, _, _ = multipletests(p, alpha=0.05, method="fdr_bh")

    elegiveis["I_local"] = lisa.Is
    elegiveis["p_bilateral"] = p
    elegiveis["q_fdr_BH"] = q
    elegiveis["quadrante"] = [ROTULOS[int(v)] for v in lisa.q]
    elegiveis["classe_exploratoria"] = np.where(p<0.05, elegiveis["quadrante"], "Não significativo")
    elegiveis["classe_FDR"] = np.where(rejeita, elegiveis["quadrante"], "Não significativo")
    painel = painel.merge(elegiveis[[a.codigo,"I_local","p_bilateral","q_fdr_BH",
                 "quadrante","classe_exploratoria","classe_FDR"]], how="left", on=a.codigo,
                 validate="one_to_one")
    painel["classe_FDR"] = painel["classe_FDR"].fillna("Sem série completa")
    painel.to_file(out/"ICAE_Moran_LISA_estado.gpkg", driver="GPKG",
                   layer="municipios", index=False)
    painel.drop(columns="geometry").to_csv(out/"ICAE_Moran_LISA_estado.csv",
                                            index=False, sep=";", decimal=",")
    with (out/"metadados.txt").open("w",encoding="utf8") as f:
        f.write(f"n={len(elegiveis)}; KNN k={a.k}; permutacoes={a.permutacoes}; seed={a.seed}\n")
        f.write("p bilateral condicional centrado em média das simulações; BH em todo universo elegível.\n")
        f.write("Valide a fórmula do ICAE, a origem dos dados e a geometria antes de publicar.\n")
    print(f"Concluído: {len(elegiveis)} municípios elegíveis. Saída: {out}")

if __name__ == "__main__":
    main()
