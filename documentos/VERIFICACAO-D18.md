# Evidência de regressão D18 — EXEGESE

28/12/2026. Candidato 0.1.0-d18.candidate.1; laboratório Linux/POSIX.

**92/92 testes aprovados (89 anteriores + 3 novos).** Tríade: 369/369 (353 anteriores + 16 novos), além de três verificações D0 de formato. Executados inicialmente na baseline D17: 1/3 novos casos falharam neste repositório (11/16 na tríade); todos passaram na D18.

## Casos novos

- `test_conflict_at_insert_not_reported_as_taught`
- `test_same_instruction_replay_keeps_first_proof`
- `test_existing_conflict_not_replaced`


## Reprodução (pasta pai dos três repositórios)

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

Testes, exemplos, contratos e artefatos D14–D17 anteriores preservados byte a byte; quatro schemas e módulos compartilhados proof.py e goal_logic.py conferidos contra MANIFEST-D18. Word aberto e renderizado em LibreOffice: 2 páginas, 1 desenho(s) com fontes DOT/Mermaid. Conferência visual sem cortes.

Ensaio de interrupção do processo real após commit da prova (relógio simulado para expiração de lease), leitura concorrente de duas conexões WAL, falhas/interferências injetadas controladas (trigger de ensino e recibos duplicados de bancos isolados). Sem inferir processo parado pela lease, sem snapshot global entre bancos, sem migração, reparo de registros históricos, nova tela, capacidade ou homologação Windows/BIM/CAIN.
