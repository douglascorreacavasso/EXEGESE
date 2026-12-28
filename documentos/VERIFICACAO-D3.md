# Verificação D3 — 28/12/2026

Linux 6.18.64 x86_64, Python 3.12.16; arquivos temporários reais em laboratório. Nenhum acesso físico, instalação, Windows real, CI remoto ou homologação.

| Bateria | D1/D2 preservados | D3 novos | Final |
|---|---:|---:|---:|
| EXEGESE | 10 | 5 | 15/15 |
| Executor | 12 | 6 | 18/18 |
| Tríade | 30 | 16 | 46/46 |
| Total unittest | 52 | 27 | 79/79 |

Regressões D0 nos três repositórios: 3 schemas, 3 fixtures, 7 negativos, 3 hashes e correlação por execução: todas OK. Inclui os encerramentos reais de subprocesso D2 e seus cenários de expiração antecipada de lease em fixture.

Provas D3: aliases preservam nome; literal e clarificação sem novo comando; rejeição por interseção de catálogo; contagem UTF-8 real, case-sensitive e sem regex; UTF-8 inválido e limites recusados; sonda POSIX e recusa Windows simulada; Executor barra candidato sem listagem, não observado ou fora de orçamento/dependência. Busca integrada descobre alvo desconhecido, testa alternativas, pula as dispensadas, mantém plano após reabrir três DBs, recusa propostas de caminho malicioso ou duplicatas, fallback por exceção, recusa orçamento/capacidade insuficiente, cancela, não conclui com hash errado, diretório vazio ou nome fora da gramática, respeita limite, continua se arquivo some. Critério de contagem literal agregado a DAG comum.

Exemplo pareado em fixture: a.txt mismatch, b.txt alvo, c.txt outro. Ordem determinística: 3 recibos incluindo listagem. Callback controlado reordena b.txt primeiro: 2 recibos. Propostas falsas não foram executadas. Isso não mede criatividade ou eficácia de CAIN real.

## Reprodução

Diretórios irmãos IMPETO, EXEGESE, EXECUTOR-UNIVERSAL; instalar requisitos em ambiente virtual via IMPETO/testes/requirements.txt.

```bash
for d in IMPETO EXEGESE EXECUTOR-UNIVERSAL; do python "$d/testes/test_contratos.py"; done
PYTHONPATH=EXEGESE/programa python -m unittest discover -s EXEGESE/testes -p 'test_interpretador_d*.py' -v
PYTHONPATH=EXECUTOR-UNIVERSAL/programa python -m unittest discover -s EXECUTOR-UNIVERSAL/testes -p 'test_executor_d*.py' -v
PYTHONPATH=IMPETO/programa:EXEGESE/programa:EXECUTOR-UNIVERSAL/programa python -m unittest discover -s IMPETO/testes -p 'test_integracao_d*.py' -v
```

Sem integração efetiva CAIN/MÉTIS/BIM/Gerente/MOTRIZ, aprendizado neural, efeitos mutáveis, Windows/macOS/Android, UI ou instalação. Candidato, não homologado.
