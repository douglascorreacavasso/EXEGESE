# Verificação D7 — EXEGESE

28/12/2026. Linux x86_64, Python 3.12.16, arquivos temporários e workers locais.

| Suíte | D6 | Novos | Aprovados |
|---|---:|---:|---:|
| EXEGESE | 34 | 6 | 40 |
| Executor | 35 | 6 | 41 |
| Integração ÍMPETO | 71 | 9 | 80 |
| Total | 140 | 21 | 161 |

40 testes próprios, 6 novos. Bifurcação, ciclo, IDs repetidos, referência inexistente, ambiguidade, autorização, orçamento/catálogo e gramática. Teste integrado de worker real retorna DAG e ÍMPETO valida objetivos.

Três regressões D0 separadas: cada 3 schemas, 3 fixtures, 7 negativos, hashes e correlação. Schemas D0 e envelope D4 inalterados.

## Reprodução

```bash
export PYTHONPATH="$PWD/IMPETO/programa:$PWD/EXEGESE/programa:$PWD/EXECUTOR-UNIVERSAL/programa"
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  python -m unittest discover -s "$d/testes" -q || exit
  python "$d/testes/test_contratos.py" || exit
done
```

Diretório pai dos três clones (local ÍMPETO como IMPETO). A reordenação D7 usa fornecedor de envelope determinístico, sem CAIN/Ollama real; o D6 conserva double HTTP. Windows simulado apenas para recusa de plataforma, sem adaptador funcional. Sem instalação PC físico, BIM real, CI remoto, segurança externa homologada ou benchmark geral. Candidato sem merge.
