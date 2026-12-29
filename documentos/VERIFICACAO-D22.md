# Verificação D22 — EXEGESE — continuidade do comando tipado

29/12/2026. Candidato 0.1.0-d22.candidate.1. **101/101 (suíte D21 preservada).** 416/416 testes locais (412 regressões D21 + 4 casos novos do ÍMPETO), três verificações D0 de formato. Ensaio POSIX em processos separados: 8 critérios/6 capacidades, 8 traduções/recibos/journals, 10 ticks. Windows real (CI 52577969251, Python 3.12): aprovado, mesmos 8 critérios, 6 capacidades, 8 traduções, 8 recibos, 8 journals, 10 ticks e zero reexecuções. O laboratório não homologa produção.

## Reprodução

Com os três repositórios lado a lado e branches candidatas selecionadas:

```powershell
python -m pip install -r IMPETO/testes/requirements.txt
python IMPETO/exemplos/triade_d22_lab.py --allow-lab --profile windows
```

Em POSIX, usar explicitamente `--profile posix`. A bancada cria somente fixtures temporárias; a espera do lease usa relógio real. Uma execução pode levar mais de 60 segundos. Não há fallback nem patch de banco/relógio.

| Fase | Resultado exigido |
|---|---|
| Gate | Diagnóstico e prévia de objetivo/DAG; aprovação explícita; nenhum recibo/registro de tradução. |
| Ticks 1–2 | Duas tarefas verificadas; pausa; coordenador fecha os bancos e sai. |
| Tick 3 | Executor grava o recibo de task-003; coordenador encerra com exit 73 antes de registrar a prova. |
| Lease | Reserva 3 em aberto; missão dispatching; confirmação de parada exigida e espera real de 60 s. |
| Tick 4 | Reserva 3 abandonada sem reembolso; lookup indisponível injetado, reserva 4 deferred. |
| Ticks 5–10 | Lookup da tarefa 3; concluir tarefas 4–8; carteira fechada; histórico idêntico, sem replay. |

**Evidência:** [CI Windows 52577969251](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52577969251), commit do ensaio `15d9af7423dbf49cb8c5b4335a05e2cb2e56c043`. EXEGESE/Executor fixados na D21. Windows real (CI 52577969251, Python 3.12): aprovado, mesmos 8 critérios, 6 capacidades, 8 traduções, 8 recibos, 8 journals, 10 ticks e zero reexecuções. O laboratório não homologa produção.

Não foi alterado nenhum núcleo de produção, schema, prova comum ou lógica de critérios. A bancada não prova tolerância a falta de energia, corrupção de SQLite ou concorrência externa. O lookup indisponível foi injetado deliberadamente; a morte do processo foi real. BIM/CAIN/Gerente, GUI funcional, macOS e instalação no PC do usuário ainda não homologados.
