# Evidência de regressão D17 — EXEGESE

28/12/2026. Candidato 0.1.0-d17.candidate.1; laboratório Linux/POSIX.

**89/89 testes aprovados (86 anteriores + 3 novos).** Tríade: 353/353 (331 anteriores + 22 novos), além de três verificações D0 de formato. Executados inicialmente na baseline D16: 2/3 dos novos casos falharam neste repositório (17/22 na tríade); todos passaram na D17.

## Casos novos

- `test_os_access_failure_is_unavailable`
- `test_policy_denial_still_denied`
- `test_retry_after_unavailability_keeps_canonical_command`


## Reprodução (pasta pai dos três repositórios)

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

Testes, exemplos, contratos e artefatos D14–D16 anteriores preservados byte a byte; quatro schemas e módulos compartilhados proof.py e goal_logic.py conferidos contra MANIFEST-D17. Word aberto e renderizado em LibreOffice: 2 páginas, 1 desenho(s) com fontes DOT/Mermaid. Conferência visual sem cortes.

Os casos incluem falhas injetadas controladas e subprocessos reais, inclusive banco do EXEGESE temporariamente inacessível, restaurado antes de retomada autorizada. A classificação não assegura que a infraestrutura será restaurada; não há repetição ilimitada, reembolso de reserva ou autorização adicional. Não há migração, tela nova, capacidade adicional nem homologação Windows/BIM/CAIN.

