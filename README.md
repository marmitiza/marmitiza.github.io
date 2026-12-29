# Site da Marmitiza

Site de uma página da app Marmitiza, estático e sem cookies.
No ar em https://reinaldoccirilo.github.io/marmitiza-site/

## Alterar e publicar
1. Edita os ficheiros em `fonte/` ou os dados em `dados.json`. Nunca edites `docs/`: é apagada e refeita.
2. Corre `python3 construir.py --final`. O comando recusa se faltar algum dado.
3. Faz commit e push para `main`. O GitHub Pages publica a pasta `docs/`.

Para ver antes: `python3 -m http.server 8080 --directory docs` e abre http://localhost:8080

## `dados.json`
| Campo | Formato |
|---|---|
| `dominio` | `omeudominio.pt` ou `conta.github.io/site`, sem `https://` |
| `email` | quando existir, substitui o contacto pelo GitHub |
| `repositorio` | `https://github.com/conta/nome`, usado enquanto não há e-mail |
| `titular` | dono da Marmitiza |
| `alojamento` | aparece na página de privacidade |

Quando algo mudar na app, revê a secção «Em que ponto está».

As letras Bricolage Grotesque e Figtree têm licença OFL (`fonte/fontes/`). O logótipo, os ecrãs, as imagens e os textos da Marmitiza são de Reinaldo Cirilo, com todos os direitos reservados.
