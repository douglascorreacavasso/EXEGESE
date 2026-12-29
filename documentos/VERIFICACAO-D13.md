# Evidência D13 — EXEGESE

28/12/2026 — candidato Linux/POSIX.

76 testes locais, seis novos. Prova sintética de igualdade, diferença, critério e escopo; integração com arquivos reais confirmou conteúdo igual em dois nomes e diferença no mesmo nome após edição, com um recibo por missão.

289 testes unitários e integrados aprovados (76 EXEGESE, 87 Executor, 126 ÍMPETO); 20 novos e 269 regressões. Três verificações D0 adicionais de formato. Laboratório Linux/POSIX, sem CI remota.

## Reprodução

Na pasta pai dos três repositórios:

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

Ensaios de interrupção encerram subprocessos reais via os._exit com pontos de falha controlados em diretórios temporários; não equivalem a queda de energia. Testes de comparação unitários usam provas construídas; integração lê arquivos temporários reais. Windows nativo, BIM/CAIN real, serviço instalado e homologação não comprovados.

**Limites locais:** Fingerprint não prova mesmo inode, renomeação, autoria, ordem temporal ou existência atual. Hash não autentica fonte externa. Nenhuma nova permissão de operação.
