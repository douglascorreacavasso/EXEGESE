# Evidência de verificação D11 — EXEGESE

28/12/2026 · candidato Linux/POSIX.

64 testes locais, seis novos; incluem referência única/ambígua/ausente, entradas indevidas e correlações alteradas. Integração com workers reais confirma dois candidatos, um nome exato, nenhuma leitura extra e rejeição de journal adulterado.

246 testes unitários e de integração aprovados (64 EXEGESE, 69 Executor, 113 ÍMPETO); 24 novos e 222 regressões. Três verificações D0 adicionais de formato (3 schemas, 3 fixtures, 7 negativos, 3 hashes e correlação de IDs por repositório). Laboratório Linux/POSIX; sem CI remota.

## Reprodução local

Na pasta pai contendo os três repositórios (nomes IMPETO, EXEGESE e EXECUTOR-UNIVERSAL):

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

Nomes de arquivos e dados de teste são sintéticos; operações reais somente em diretórios temporários. Comparação de evento e execução manual é ensaio pequeno com orçamento pareado, não benchmark.

**Não comprovado:** Snapshot pode estar obsoleto. Nomes ASCII delimitados e comparação literal, sem glob. Não autoriza escrita, não gera comandos e não confia em recibos externos não autenticados. BIM/CAIN reais, instalação física, homologação e CI remota pendentes.
