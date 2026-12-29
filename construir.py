#!/usr/bin/env python3
"""Gera docs/ a partir de fonte/ e dados.json.

    python3 construir.py          pré-visualização; o que falta aparece a amarelo
    python3 construir.py --final  para publicar; recusa se faltar algum dado
"""
import html, json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
NOMES = {"dominio": "endereço", "email": "e-mail ou repositorio", "titular": "titular", "alojamento": "serviço de alojamento"}
dados = {k: str(v).strip() for k, v in json.loads((RAIZ / "dados.json").read_text(encoding="utf-8")).items()}
repo = dados.get("repositorio", "")
if repo and not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", repo):
    sys.exit("ERRO: o repositorio escreve-se como https://github.com/conta/nome")
falta = [n for k, n in NOMES.items() if not dados.get(k) and not (k == "email" and repo)]
if dados.get("dominio") and not re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+(/[\w-]+)*", dados["dominio"]):
    sys.exit("ERRO: o endereço escreve-se sem https:// e sem barra no fim, por exemplo marmitiza.pt ou conta.github.io/site")
if dados.get("email") and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", dados["email"]):
    sys.exit("ERRO: o e-mail não parece válido")
if "--final" in sys.argv and falta:
    sys.exit("ERRO: falta preencher em dados.json: " + ", ".join(falta))
# O contacto é o e-mail; enquanto não houver, são as mensagens públicas do GitHub.
if repo and not dados.get("email"):
    lig = f'<a href="{repo}/issues">mensagens no GitHub</a>'
    blocos = {"contacto": lig + " (públicas)",
              "frase_contacto": f'Deixa uma mensagem <a href="{repo}/issues">no GitHub</a>. Precisas de uma conta gratuita e o que escreveres fica público.',
              "se_escreveres": "As mensagens no GitHub são públicas: não ponhas nelas dados pessoais nem de saúde. Podes apagar as tuas ou pedir que as apaguemos. O GitHub trata os dados da tua conta segundo a política dele."}
else:
    lig = '<a href="mailto:{{email}}">{{email}}</a>'
    blocos = {"contacto": lig, "frase_contacto": f"Escreve para {lig}.",
              "se_escreveres": "Usamos o teu e-mail e o que nos contares só para te responder. Podes pedir que apaguemos a conversa."}
saida = RAIZ / "docs"
if saida.exists():
    shutil.rmtree(saida)
shutil.copytree(RAIZ / "fonte", saida, ignore=shutil.ignore_patterns(".DS_Store"))
for f in saida.glob("*.html"):
    t = f.read_text(encoding="utf-8")
    for k, v in blocos.items():
        t = t.replace("{{" + k + "}}", v)
    for k, n in NOMES.items():
        if dados.get(k):
            t = t.replace("{{" + k + "}}", html.escape(dados[k]))
        else:  # dentro de atributos fica texto simples; no texto visível fica assinalado
            t = re.sub(r'(="[^"]*)\{\{' + k + r'\}\}', r"\1por-definir", t)
            t = t.replace("{{" + k + "}}", f'<span class="falta">{n} por definir</span>')
    f.write_text(t, encoding="utf-8")
(saida / ".nojekyll").touch()
print("Pronto em docs/." + (" Falta: " + ", ".join(falta) + "." if falta else " Pode ser publicado."))
