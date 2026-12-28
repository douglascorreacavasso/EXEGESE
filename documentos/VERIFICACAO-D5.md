# Verificação D5 — 28/12/2026

Linux x86_64 6.18.64, Python 3.12.16. Diretórios temporários, read-only nos arquivos alvo; sem PC físico, Windows real ou integração CAIN/BIM.

| Bateria | D1–D4 preservados | D5 novos | Final |
|---|---:|---:|---:|
| EXEGESE | 22 | 6 | 28/28 |
| Executor | 25 | 5 | 30/30 |
| Integração | 60 | 5 | 65/65 |
| Total unittest | 107 | 16 | 123/123 |

D0: 3 execuções contratuais OK. D5: busca por texto com dois arquivos de contagens distintas, processos reais do D4, primeira missão 3 recibos e segunda 2, experiências por objetivo textual separadas, ausência de alvo não conclui, limite/literal inválido rejeitados. Ensino de alias confirmado com recibo real e teste em worker separado. Testes unitários de alias usam recibo estrutural sintético expressamente declarado; cobrem confirmação, persistência, partição, catálogo, evidência adulterada e não substituição de gramática válida. Telemetria real de recibos, replay sem duplicata, falha negativa, recusa de capacidade/escopo, literal vinculado e reabertura da base.

Reprodução:
```bash
for d in IMPETO EXEGESE EXECUTOR-UNIVERSAL; do python "$d/testes/test_contratos.py"; done
PYTHONPATH=EXEGESE/programa python -m unittest discover -s EXEGESE/testes -p 'test_interpretador_d*.py' -v
PYTHONPATH=EXECUTOR-UNIVERSAL/programa python -m unittest discover -s EXECUTOR-UNIVERSAL/testes -p 'test_executor_d*.py' -v
PYTHONPATH=IMPETO/programa:EXEGESE/programa:EXECUTOR-UNIVERSAL/programa python -m unittest discover -s IMPETO/testes -p 'test_integracao_d*.py' -v
```

Comparação de fixture, sem ganho generalizado. Nenhum treino de RN, LLM, CAIN real ou suporte Windows; versão candidata sem homologação.
