# Evidência de laboratório — D1 (28/12/2026)

Candidato local, não homologação. Ambiente Linux x86_64 (kernel 6.18.64), Python 3.12.16, jsonschema instalado. Todos os arquivos manipulados são fixtures temporárias criadas pelo teste; operações de leitura e hashes são reais. Sem acesso físico ao PC do usuário.

## Resultados finais

| Bateria | Executado | Resultado |
|---|---:|---|
| Validação D0 em cada repo (3 execuções) | 3 schemas, 3 exemplos, 7 negativos, 3 hashes por repo | OK nas 3 |
| EXEGESE unitário | 4 testes | 4 OK |
| Executor unitário | 5 testes | 5 OK |
| Tríade integrada | 15 testes | 15 OK |

Total da bateria unittest: 24 testes aprovados, 0 falhas na última execução. A primeira repetição após introduzir vínculo imutável do banco detectou que um cenário negativo tentava reutilizar banco com missão alterada; corrigido o cenário para utilizar banco novo, mantendo a recusa. Reexecução completa aprovada.

Teste de missão: listagem de 2 arquivos e dois hashes reais após uma única ativação; três recibos duráveis; reinício controlado, replay sem novo recibo, falha independente sem falso sucesso, evidência adulterada e fixture rejeitadas, escopo divergente, travessia, symlink, hardlink, orçamento, colisão, verificador incorreto e critério impossível. Resultados cobrem o piloto, não os gates PTSA completos.

## Reproduzir

A partir de um diretório contendo as três branches candidatas irmãs: `IMPETO` (repo remoto `-MPETO`), `EXEGESE`, `EXECUTOR-UNIVERSAL`. Linux; instalar dependências em virtualenv a partir de `IMPETO/testes/requirements.txt`.

```bash
for d in IMPETO EXEGESE EXECUTOR-UNIVERSAL; do python "$d/testes/test_contratos.py"; done
PYTHONPATH=EXEGESE/programa python EXEGESE/testes/test_interpretador_d1.py
PYTHONPATH=EXECUTOR-UNIVERSAL/programa python EXECUTOR-UNIVERSAL/testes/test_executor_d1.py
PYTHONPATH=IMPETO/programa:EXEGESE/programa:EXECUTOR-UNIVERSAL/programa python IMPETO/testes/test_integracao_d1.py
```

Não houve teste em Windows, macOS, Android, instalações físicas, CI remoto, rede neural, CAIN, MÉTIS ou BIM nesta rodada. Não promover a main por esta prova isolada.
