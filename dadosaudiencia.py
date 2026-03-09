import pandas as pd
from datetime import datetime, timedelta

# =====================================
# AUDIÊNCIAS (204 EXIBIÇÕES)
# 203 capítulos + reprise final
# =====================================

audiencias = [
45,45,43,43,41,36,
43,40,41,40,40,35,
32,39,40,38,38,35,
42,43,38,42,37,33,
43,42,41,42,43,38,
44,43,37,39,41,36,
39,43,39,39,39,36,
42,42,38,42,41,39,
46,43,41,37,40,39,
44,47,44,46,44,39,
44,46,44,43,44,39,
45,46,44,45,46,42,
45,47,47,46,47,42,
50,48,49,50,49,46,
51,49,51,49,46,42,
49,47,47,48,45,42,
51,48,46,46,45,42,
49,47,44,49,45,44,
52,48,47,50,47,39,
52,48,52,51,49,44,
51,48,50,50,50,45,
54,51,50,51,49,41,
54,52,49,52,47,46,
55,51,50,53,49,45,
51,48,49,50,48,49,
58,54,51,51,49,48,
50,50,48,51,48,45,
55,54,52,53,51,47,
52,52,49,51,49,46,
54,51,54,53,51,50,
53,53,51,56,48,43,
56,51,48,51,48,46,
51,49,49,51,51,45,
56,57,52,57,61,43
]

# =====================================
# GERAR DATAS
# =====================================

inicio = datetime(2003,2,17)
fim = datetime(2003,10,11)  # inclui reprise

datas = []
d = inicio

while d <= fim:
    if d.weekday() != 6:  # pula domingo
        datas.append(d)
    d += timedelta(days=1)

# =====================================
# CAPÍTULOS
# =====================================

capitulos = list(range(1,204)) + ["Reprise"]

# =====================================
# DATAFRAME
# =====================================

df = pd.DataFrame({
    "capitulo": capitulos,
    "data": datas,
    "audiencia": audiencias
})

df["data"] = pd.to_datetime(df["data"])
df["data_br"] = df["data"].dt.strftime("%d/%m/%Y")

dias = {
"Monday":"Segunda",
"Tuesday":"Terça",
"Wednesday":"Quarta",
"Thursday":"Quinta",
"Friday":"Sexta",
"Saturday":"Sábado"
}

df["dia_semana"] = df["data"].dt.day_name().map(dias)

# =====================================
# FREQUÊNCIA DAS AUDIÊNCIAS
# =====================================

print("\nFREQUÊNCIA DE CADA AUDIÊNCIA\n")
print(df["audiencia"].value_counts().sort_index())

# =====================================
# MAIS E MENOS FREQUENTES
# =====================================

print("\nAUDIÊNCIA MAIS FREQUENTE\n")
print(df["audiencia"].mode())

print("\nAUDIÊNCIAS MENOS FREQUENTES\n")
freq = df["audiencia"].value_counts()
print(freq[freq == freq.min()])

# =====================================
# RANKING POR DIA DA SEMANA
# =====================================

print("\nRANKING POR DIA DA SEMANA\n")

for dia, grupo in df.groupby("dia_semana"):
    print("\n", dia)
    print(grupo.sort_values("audiencia", ascending=False)[["capitulo","data_br","audiencia"]])

# =====================================
# RANKING GERAL (204 EXIBIÇÕES)
# =====================================

ranking = df.sort_values(
    ["audiencia", "data"],
    ascending=[False, True]
)

print("\nRANKING GERAL (INCLUINDO REPRISE)\n")

for pos, (_, linha) in enumerate(ranking.iterrows(), start=1):
    print(f"{pos}º - Capítulo {linha['capitulo']} | {linha['data_br']} | Audiência: {linha['audiencia']}")
    
# =====================================
# MÉDIA POR DIA DA SEMANA
# =====================================

print("\nMÉDIA DE AUDIÊNCIA POR DIA DA SEMANA\n")

media_dias = df.groupby("dia_semana")["audiencia"].mean().sort_values(ascending=False)

for dia, media in media_dias.items():
    print(f"{dia}: {media:.2f}")