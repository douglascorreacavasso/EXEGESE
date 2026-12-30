# Evidência de regressão D16 — EXEGESE

28/12/2026. Candidato 0.1.0-d16.candidate.1, laboratório Linux/POSIX.

**86/86 testes aprovados (83 anteriores + 3 novos).** Tríade: 331/331, sendo 311 regressões D15 e 20 casos novos; três verificações D0 de formato adicionais. Novos casos executados primeiro na baseline D15: 2/3 falharam; todos passaram no D16.

## Casos novos

- `test_conflict_diagnosed_not_compiled`
- `test_minimum_bytes_unicode_conflict`
- `test_different_paths_are_independent`

## Reprodução (pasta pai dos três repositórios)

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

Comparação da baseline D15: testes e exemplos anteriores, quatro schemas, contratos anteriores, provas D15 e páginas/maquetes D14 preservados byte a byte. Hash do código puro de coerência idêntico nos três receptores e registrado no MANIFEST-D16. Word aberto e renderizado usando LibreOffice, 2 páginas, 1 desenho(s) com fonte DOT/Mermaid. Revisão visual sem cortes.

Bancos e arquivos temporários; relógio, interrupção pós-commit e condições de cancelamento simulados nos casos pertinentes. Demais regressões incluem subprocessos reais controlados. Sem migração histórica, nova interface, adaptador ou integração externa homologada; não equivale a validação no Windows/BIM/CAIN. Não há solver geral nem snapshot físico comum.
