"""ICAE-Esq; três eixos, sem dados epidemiológicos. Python, Pandas, NumPy."""
from pathlib import Path
import pandas as pd, numpy as np
p=Path(__file__).resolve().parent
d=pd.read_csv(p/'ICAE_Esq_Tres_Eixos_2014_2024.csv',sep=';',decimal=',',dtype={'codigo_ibge':str})
param=pd.read_csv(p/'ICAE_Esq_Parametros_Originais.csv',sep=';',decimal=',').set_index('componente')
def S(x,comp):
    q=param.loc[comp]
    return ((x-q.p05)/(q.p95-q.p05)).clip(0,1)
# Escalas de magnitude preservadas; H e P adotam convenções direcionais explícitas.
d['H']=S(d.chuva_apac_anual_mm,'chuva').where(d.chuva_ano_completo==1)
d['P']=1-S(d.vegetacao_natural_pct,'vegetacao')
t=pd.read_csv(p/'curva_termica_Aslan_2024.csv').sort_values('Temperature')
assert not t.Temperature.duplicated().any()
y=t['Our Prediction'].to_numpy()
d['T']=np.interp(d.temperatura_nasa_c,t.Temperature,y/y.max(),left=np.nan,right=np.nan)
d['T']=d['T'].where(d.cobertura_temp_pct.eq(100))
for k in ['H','T','P']:
    assert d[k].dropna().between(0,1).all()
assert len(d)==2024 and d.codigo_ibge.nunique()==184 and not d.duplicated(['codigo_ibge','ano']).any()
d['status_componentes']=np.where(d[['H','T','P']].notna().all(axis=1),'COMPLETOS','INCOMPLETOS')
d.to_csv(p/'ICAE_Esq_Componentes_Adequabilidade_2014_2024.csv',sep=';',decimal=',',encoding='utf-8-sig',index=False)
print(d[['H','T','P']].describe())
print(d.status_componentes.value_counts())
