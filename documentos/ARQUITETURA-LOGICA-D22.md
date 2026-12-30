# EXEGESE — continuidade do comando tipado

29/12/2026. Candidato `0.1.0-d22.candidate.1`.

A interpretação independe do sistema operacional. O catálogo do Executor restringe as capacidades. O EXEGESE prepara a prévia do objetivo e o DAG de oito tarefas sem gravar traduções. Quando o coordenador retoma o despacho perdido, usa o comando persistido, não uma interpretação nova.

## Regras

| Regra | Decisão |
|---|---|
| Catálogo | Seis capacidades de leitura; autorização e disponibilidade intersectadas, nenhuma listagem. |
| Prévia | Diagnóstico, prévia automática e cadeia explícita; zero traduções gravadas antes da aprovação. |
| Tradução | Comando tipado e determinístico com escopo, inputs, dependência e idempotência. |
| Retomada | Tarefa 3 não é retraduzida; somente tarefas 4–8 recebem novos comandos. O histórico de três traduções fica idêntico. |

## Fluxograma

![Fluxo D22](diagramas/D22-logica.png)

[DOT](diagramas/D22-logica.dot) — [Mermaid](diagramas/D22-logica.mmd).

## Estados e fronteiras

| Componente | Responsabilidade |
|---|---|
| clarification.py / objective.py | Diagnosticar recorte e oito critérios; prévia sem alteração persistente. |
| dag.py / core.py | Montar oito contratos e cadeia explícita; interpretar só quando autorizado. |
| worker.py / interpretations | Identidade por escopo/missão/tarefa e comando canônico; 8 linhas, sem alterações nas 3 anteriores. |
| Tela D14 (maquete) | Mostrar catálogo e DAG, estado da prévia, comando persistido e diagnóstico de indisponibilidade sem nova proposta. |

## Sequência de retomada

| Fase | Evidência |
|---|---|
| Gate | Diagnóstico e prévia de objetivo/DAG; aprovação explícita; nenhum recibo/registro de tradução. |
| Ticks 1–2 | Duas tarefas verificadas; pausa; coordenador fecha os bancos e sai. |
| Tick 3 | Executor grava o recibo de task-003; coordenador encerra com exit 73 antes de registrar a prova. |
| Lease | Reserva 3 em aberto; missão dispatching; confirmação de parada exigida e espera real de 60 s. |
| Tick 4 | Reserva 3 abandonada sem reembolso; lookup indisponível injetado, reserva 4 deferred. |
| Ticks 5–10 | Lookup da tarefa 3; concluir tarefas 4–8; carteira fechada; histórico idêntico, sem replay. |

Escopo: leitura estática de a.txt em fixture própria, cadeia de oito tarefas, máximo de uma tentativa por tarefa, limite de dez reservas, prazo de missão de 300 s. A raiz Windows exige autorização local e identidade NTFS conforme D21; sem fallback. Nenhuma escrita no alvo, shell, rede operacional, busca dinâmica, nova capacidade, schema ou migração.

101/101 (suíte D21 preservada). 416/416 testes locais (412 regressões D21 + 4 casos novos do ÍMPETO), três verificações D0 de formato. Ensaio POSIX em processos separados: 8 critérios/6 capacidades, 8 traduções/recibos/journals, 10 ticks. Windows real (CI 52577969251, Python 3.12): aprovado, mesmos 8 critérios, 6 capacidades, 8 traduções, 8 recibos, 8 journals, 10 ticks e zero reexecuções. O laboratório não homologa produção.

[Execução nativa do laboratório](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52577969251). Commit testado do coordenador: `15d9af7423dbf49cb8c5b4335a05e2cb2e56c043`. EXEGESE `49231e8f723c7f94d8e74f68b6fac600c7d00434` e Executor `f3e32957fd84d12eece4b5bf226f49f2b0311555`, fixados no workflow.

Não foi alterado nenhum núcleo de produção, schema, prova comum ou lógica de critérios. A bancada não prova tolerância a falta de energia, corrupção de SQLite ou concorrência externa. O lookup indisponível foi injetado deliberadamente; a morte do processo foi real. BIM/CAIN/Gerente, GUI funcional, macOS e instalação no PC do usuário ainda não homologados.

Próximo gate: Validar o catálogo e reuso da interpretação quando a ativação ocorrer por evento local supervisionado.
