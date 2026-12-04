"""Confere se todos os arquivos citados no docs.md existem na pasta de entrega.
Uso: coloque este arquivo na mesma pasta do docs.md e rode  python verificar_entrega.py
"""
import os
import re
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(PASTA, "docs.md")
if not os.path.exists(DOCS):
    sys.exit("docs.md não encontrado nesta pasta.")
txt = open(DOCS, encoding="utf-8").read()

caminhos = set()
for m in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", txt):          # imagens
    if not m.startswith("http"):
        caminhos.add(m.strip())
for m in re.findall(r"`([A-Za-z0-9_./-]+\.(?:png|csv|xlsx|ipynb|html|joblib|json))`", txt):   # arquivos citados
    caminhos.add(m)
for m in re.findall(r"`([A-Za-z0-9_]+(?:/[A-Za-z0-9_]+)*/)`", txt):                           # pastas citadas
    caminhos.add(m)

# nomes de arquivos citados sem pasta e que vivem em subpastas
SEM_PASTA = {"modelo_final.joblib": "saida_modelo_final/modelo_final.joblib",
             "previsoes_knime.xlsx": "Projeto_Clima_v2_com_PIB/previsoes_knime.xlsx"}

faltando = []
for c in sorted(caminhos):
    alvo = SEM_PASTA.get(c, c)
    if not os.path.exists(os.path.join(PASTA, *alvo.strip("/").split("/"))):
        faltando.append(alvo)

lixo = []
for raiz, dirs, arqs in os.walk(PASTA):
    for d in dirs:
        if d == ".ipynb_checkpoints":
            lixo.append(os.path.relpath(os.path.join(raiz, d), PASTA))
    for a in arqs:
        if a.startswith("cache_") or (a.endswith(".xlsx") and a.startswith(("Riscos_Climaticos", "Expectativa_Vida"))):
            lixo.append(os.path.relpath(os.path.join(raiz, a), PASTA))

print(f"{len(caminhos)} caminhos citados no docs.md")
if faltando:
    print(f"\nFALTANDO ({len(faltando)}):")
    for f in faltando:
        print("  -", f)
else:
    print("\nTudo certo: todos os arquivos citados existem.")
if lixo:
    print(f"\nRemova antes de compactar ({len(lixo)}):")
    for f in lixo:
        print("  -", f)
