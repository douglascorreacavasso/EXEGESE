# Evidência de regressão D20 — EXEGESE

29/12/2026. Candidato 0.1.0-d20.candidate.1; Linux/POSIX.

**99/99 testes (96 anteriores + 3 novos); 2/3 casos novos não passavam na D19.** 397/397 testes locais (384 anteriores + 13 novos); dez dos treze casos falhavam na D19. Três verificações D0 de formato também aprovadas.

Ensaio real IPC: nove critérios estáticos, sete capacidades de leitura, uma semente de listagem. Aprovação explícita; pausa com três tarefas concluídas, reabertura de SQLite, retomada até nove; nove traduções, nove recibos e nove registros de journal; nova retomada não repete trabalho; arquivo intacto. Serviço de relógio D12: finished / 1 poll / completed / 1 passo reservado.

## Reprodução

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
python IMPETO/exemplos/local_service_lab.py --allow-lab
python EXECUTOR-UNIVERSAL/exemplos/windows_d12_lab.py --allow-native
```

Último comando confirma recusa em Linux, exit 2, não execução nativa. Novos casos em `testes/test_interpretador_d20.py`. Baseline D19 executada com os mesmos testes; regressões D0–D19 mantidas. Word D20 inclui desenho incorporado e matriz de homologação, com fonte DOT/Mermaid.

Linux/POSIX de laboratório, não instalação homologada. Sonda Windows nativa recusada neste host (exit 2, executed=false, homologated=false); macOS, Windows real, BIM e CAIN reais não homologados. Sandbox permanece API separada, não RPC. Maquetes D14 não são GUI funcional. Sem expansão de efeitos, APIs, capacidades, esquema ou bancos; sem migração nem alteração de histórico terminal. Hash não é assinatura nem prova contra adulteração arbitrária do banco.
