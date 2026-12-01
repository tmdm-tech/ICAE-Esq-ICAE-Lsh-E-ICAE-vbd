"""ICAE-Esq: cálculo ambiental independente e agregação temporal."""
import pandas as pd,numpy as np,sqlite3,json
from pathlib import Path
p=Path(__file__).resolve().parent
def read(n):return pd.read_csv(p/n,sep=';',decimal=',',dtype={'codigo_ibge':str})
def save(df,n):df.to_csv(p/n,sep=';',decimal=',',encoding='utf-8-sig',index=False)
d=read('ICAE_Esq_Componentes_Adequabilidade_2014_2024.csv')
assert len(d)==2024 and d.codigo_ibge.nunique()==184 and not d.duplicated(['codigo_ibge','ano']).any()
complete=d[['H','T','P']].notna().all(axis=1)
# Missing is not zero: formula requires three observed components.
d['ICAE_Esq']=(d['T']*(d.H+d.P-d.H*d.P)).where(complete)
d['status_ICAE']=np.where(complete,'CALCULADO','SEM_DADO_COMPLETO')
v=d.loc[complete,'ICAE_Esq']
assert len(v)==1955 and v.between(0,1).all()
assert np.allclose(v,d.loc[complete,'T']*(1-(1-d.loc[complete,'H'])*(1-d.loc[complete,'P'])),atol=1e-14)
assert d.loc[~complete,'ICAE_Esq'].isna().all()
assert (v<=d.loc[complete,'T']+1e-14).all()
annual=d[['codigo_ibge','municipio','ano','chuva_apac_anual_mm','meses_chuva_apac','temperatura_nasa_c','vegetacao_natural_pct','H','T','P','ICAE_Esq','status_ICAE']].copy()
save(annual,'ICAE_Esq_Anual_184_Municipios.csv')
blocks=[]
for lo,hi in [(2014,2017),(2018,2021),(2022,2024),(2021,2024)]:
 for code,g in annual[annual.ano.between(lo,hi)].groupby('codigo_ibge'):
  n=int(g.ICAE_Esq.count()); k=hi-lo+1
  x={'codigo_ibge':code,'municipio':g.municipio.iloc[0],'janela':f'{lo}-{hi}',
     'anos_esperados':k,'anos_ICAE_validos':n,
     'ICAE_Esq_media':g.ICAE_Esq.mean() if n==k else np.nan,
     'status_ICAE_janela':('PARCIAL_2022_2024' if k==3 else 'COMPLETA') if n==k else 'INCOMPLETA'}
  for col in ['H','T','P']:
   s=g[col];x[col+'_media']=s.mean() if s.count()==k else np.nan
  blocks.append(x)
allblocks=pd.DataFrame(blocks)
assert len(allblocks)==736 and not allblocks.duplicated(['codigo_ibge','janela']).any()
save(allblocks,'ICAE_Esq_Janelas_184_Municipios.csv')
prior=read('ICAE_Esq_Matriz_Quadrienal_Tres_Eixos.csv')
matrix=prior.merge(allblocks.drop(columns=['municipio','anos_esperados']),on=['codigo_ibge','janela'],validate='one_to_one')
assert len(matrix)==544 and matrix.codigo_ibge.nunique()==136
save(matrix,'ICAE_Esq_Matriz_Quadrienal_136_Municipios.csv')
# Scope grouping only after score calculation; no comparisons between epidemiological designations.
yr=annual.groupby('ano').agg(registros=('codigo_ibge','size'),escores_validos=('ICAE_Esq','count'),media=('ICAE_Esq','mean'),mediana=('ICAE_Esq','median'),minimo=('ICAE_Esq','min'),maximo=('ICAE_Esq','max')).reset_index()
yr['escores_ausentes']=yr.registros-yr.escores_validos
save(yr,'ICAE_Esq_Auditoria_Anual.csv')
audit={'municipios':int(d.codigo_ibge.nunique()),'registros':len(d),'validos':int(complete.sum()),'ausentes':int((~complete).sum()),'completude_pct':100*float(complete.mean()),'media':float(v.mean()),'mediana':float(v.median()),'minimo':float(v.min()),'maximo':float(v.max()),'q25':float(v.quantile(.25)),'q75':float(v.quantile(.75)),'janelas_estado':allblocks.groupby('janela').ICAE_Esq_media.count().to_dict(),'janelas_matriz':matrix.groupby('janela').ICAE_Esq_media.count().to_dict(),'n_matriz':len(matrix)}
(p/'ICAE_Esq_Auditoria.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
with sqlite3.connect(p/'ICAE_Esq_Tres_Eixos.sqlite') as c:
 for nome,table in [('icae_anual',annual),('icae_janelas_estado',allblocks),('icae_matriz_quadrienal',matrix),('icae_auditoria_anual',yr),('icae_parametros_originais',read('ICAE_Esq_Parametros_Originais.csv')),('icae_curva_termica',pd.read_csv(p/'curva_termica_Aslan_2024.csv'))]:
  table.to_sql(nome,c,index=False,if_exists='replace')
 c.execute('create unique index if not exists idx_anual on icae_anual(codigo_ibge,ano)')
 c.execute('create unique index if not exists idx_janelas on icae_janelas_estado(codigo_ibge,janela)')
 c.execute('create unique index if not exists idx_matriz on icae_matriz_quadrienal(codigo_ibge,janela)')
 assert c.execute('pragma integrity_check').fetchone()[0]=='ok'
print(json.dumps(audit,ensure_ascii=False,indent=2))
print(yr.to_string(index=False))
