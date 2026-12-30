# Verificação D4 — 28/12/2026

Linux 6.18.64 x86_64, Python 3.12.16; arquivos e bases reais temporários. Rodada candidata, não homologada. Nenhum PC físico, Windows real, CAIN/BIM, CI remoto ou instalação acessados.

| Bateria | D1–D3 preservados | D4 novos | Final |
|---|---:|---:|---:|
| EXEGESE | 15 | 7 | 22/22 |
| Executor | 18 | 7 | 25/25 |
| Integração | 46 | 14 | 60/60 |
| Total unittest | 79 | 28 | 107/107 |

3 regressões D0 de formato OK (3 schemas + 3 fixtures + 7 negativos + 3 hashes + correlação por repo). Manifesto D4 e identidade byte a byte dos envelopes checados. Os casos D2 de queda real com expiração de lease antecipada em fixture permanecem.

D4: comando correlacionado, rejeição de missão/serviço/operação diferente, clarificação, chave JSON dupla, limite de envelope, ausência/existência de recibo, replay, raiz extra rejeitada e autorização independente. Subprocessos reais de EXEGESE e Executor, execução integral de uma ativação, reconciliação após perda injetada da resposta, DBs distintos. Aprendizado: duas missões de mesmo objetivo e escopo; ordem inicial lexical, primeira 3 recibos (listagem, a.txt incompatível, b.txt alvo); reabertura da base de experiência, segunda 2 recibos (listagem e b.txt). A segunda confirma o conteúdo novamente. Teste de arquivo b.txt alterado encontra c.txt real; prova que experiência não substitui verificação. Isolamento de receptor, projeto, escopo e digest, replay não duplica, evidência adulterada não vira feedback. Proposta externa controlada válida/fora de conjunto, correlação cruzada rejeitada. Não representa avaliação estatística nem resultado do CAIN real.

Demo independente executada via `PYTHONPATH=IMPETO/programa python IMPETO/exemplos/demo-d4.py` com os três repos irmãos:
```json
{"mission":1,"status":"completed","found":"b.txt","receipts":3,"feedback_added":2,"ranking_source":"deterministic"}
{"mission":2,"status":"completed","found":"b.txt","receipts":2,"feedback_added":1,"ranking_source":"experience"}
```
A demo usa exclusivamente arquivos temporários gerados pelo próprio script e apaga o laboratório ao sair.

## Reprodução completa

Diretórios irmãos IMPETO, EXEGESE, EXECUTOR-UNIVERSAL; Python em ambiente virtual com requirements.txt dos testes.

```bash
for d in IMPETO EXEGESE EXECUTOR-UNIVERSAL; do python "$d/testes/test_contratos.py"; done
PYTHONPATH=EXEGESE/programa python -m unittest discover -s EXEGESE/testes -p 'test_interpretador_d*.py' -v
PYTHONPATH=EXECUTOR-UNIVERSAL/programa python -m unittest discover -s EXECUTOR-UNIVERSAL/testes -p 'test_executor_d*.py' -v
PYTHONPATH=IMPETO/programa:EXEGESE/programa:EXECUTOR-UNIVERSAL/programa python -m unittest discover -s IMPETO/testes -p 'test_integracao_d*.py' -v
PYTHONPATH=IMPETO/programa python IMPETO/exemplos/demo-d4.py
```

Sem homologação Windows/macOS/Android, CAIN, BIM, Gerente, MÉTIS, rede neural, UI, serviço remoto, instalação ou efeitos mutáveis. Não promover automaticamente.
