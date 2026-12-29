# Evidência de regressão D15 — EXEGESE

28/12/2026 — candidato 0.1.0-d15.candidate.1, laboratório Linux/POSIX.

**83/83 testes aprovados (76 anteriores + 7 novos).** Na tríade, 311/311 (83 EXEGESE, 94 Executor, 134 ÍMPETO), incluindo 289 regressões e 22 testes D15. As três verificações D0 de formato também passaram. Ensaios novos executados na baseline antes das correções para demonstrar as lacunas.

## Casos novos

- `test_wrong_path_not_learned`
- `test_wrong_shape_with_self_consistent_hash_rejected`
- `test_impossible_metric_rejected`
- `test_bool_is_not_count`
- `test_verified_empty_list_can_teach_translation`
- `test_dependency_text_never_split_into_ids`
- `test_catalog_snapshot_consistent_between_teach_and_translate`

## Reprodução na pasta pai dos três repositórios

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

Verificados hashes dos quatro schemas e do validador compartilhado conforme MANIFEST-D15. Todos os testes e exemplos anteriores, contratos anteriores e documentos D14 permanecem byte a byte iguais à baseline local. Word D15 aberto e renderizado em três páginas com diagrama incorporado; fontes DOT e Mermaid disponíveis. Maquetes D14 preservadas.

Testes usam arquivos e bancos temporários; provas divergentes e retornos de falha são simulados em casos direcionados. Sem migração de histórico, expansão de capacidades, CI remota comprovada, nova GUI, Windows nativo, integração BIM/CAIN real ou homologação. Hash de recibo não autentica origem.
