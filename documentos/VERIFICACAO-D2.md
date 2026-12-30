# Verificação D2 — 28/12/2026

Candidato local; Linux 6.18.64 x86_64, Python 3.12.16. Nenhuma instalação física, CI remoto ou homologação de plataforma. Arquivos-alvo temporários reais e bancos independentes; não acesso a dados do usuário.

| Bateria | D1 preservados | D2 novos | Resultado final |
|---|---:|---:|---:|
| EXEGESE | 4 | 6 | 10/10 |
| Executor | 5 | 7 | 12/12 |
| Tríade | 15 | 15 | 30/30 |
| Total unittest | 24 | 28 | 52/52 |

Regressão D0 (3 execuções): 3 schemas, 3 exemplos, 7 negativos, 3 hashes por repo; todas OK. D2 acrescenta: catálogo/interseção/limite, tamanho de arquivo real, consulta sem ação, dependências locais no Executor, chave única por tarefa, DAG/prioridade, ciclo, bloqueio transitivo, recuperação por recibo, replay limitado, cancelamento, concorrência e fence expirado, migração de corpo D1, recusa de comando divergente.

Duas quedas de processo **reais** (subprocesso termina com os._exit(73)) antes da operação e após persistência de recibo. Estado dispatching preservado; tentativa antes da validade expirar recusada; validade antecipada no banco temporário para simular passagem de 60 segundos sem esperar. Recuperação explícita: antes da operação, 2 tentativas e 1 recibo; após persistência, lookup sem novo despacho, 1 tentativa e 1 recibo. Cada missão completa com 3 recibos ao fim. Não é teste de perda de energia nem prova de recuperação em toda fronteira.

## Reproduzir (diretórios irmãos IMPETO, EXEGESE, EXECUTOR-UNIVERSAL)

Instalar requisitos em ambiente virtual com IMPETO/testes/requirements.txt. Linux.

```bash
for d in IMPETO EXEGESE EXECUTOR-UNIVERSAL; do python "$d/testes/test_contratos.py"; done
PYTHONPATH=EXEGESE/programa python -m unittest discover -s EXEGESE/testes -p 'test_interpretador_d*.py' -v
PYTHONPATH=EXECUTOR-UNIVERSAL/programa python -m unittest discover -s EXECUTOR-UNIVERSAL/testes -p 'test_executor_d*.py' -v
PYTHONPATH=IMPETO/programa:EXEGESE/programa:EXECUTOR-UNIVERSAL/programa python -m unittest discover -s IMPETO/testes -p 'test_integracao_d*.py' -v
```

Sem homologação Windows/macOS, transportes, CAIN, BIM, Gerente, MÉTIS, modelos neurais, efeitos de escrita, processos distribuídos ou UI. Não promover automaticamente. O piloto exige callbacks locais confiáveis, escopo de laboratório e autorização explícita.
