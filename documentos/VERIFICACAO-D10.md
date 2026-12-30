# Verificação D10 — EXEGESE

28/12/2026; versão 0.1.0-d10.candidate.1. Linux/Python 3.12.16, arquivos temporários e bancos independentes. Não é homologação física.

## Resultados

58 testes próprios, seis novos. Compilação de SHA-256 esperado e tamanho máximo, diagnóstico de digest inválido e limites booleano/negativo/excessivo. Duas listagens geram alternativas 1 e 3; sem escolha explícita a prévia é recusada, escolha 3 produz dependências da task-003. Índice inválido, booleano ou opção sem list_first são recusados; catálogo ainda obrigatório. Integração por worker real gera três recibos após gate.

Total conjunto: **222/222** testes (58 EXEGESE, 60 Executor, 104 integração; 21 novos), três regressões D0 de formato. Workers locais reais; sonda Windows usa double, não efeito nativo.

## Reprodução

Na pasta do repositório (três candidatos irmãos para integração):

```bash
PYTHONPATH=programa python -m unittest discover -s testes -p 'test_*.py'
python testes/test_contratos.py
```

## Limites

Estimativa de duração de recibo, não latência fim a fim. Comparação simples, não benchmark geral. Sem daemon, cancelamento instantâneo, modelo neural, adaptador Windows homologado, CAIN/Ollama real, BIM, CI remota, instalação física, escrita nos alvos ou merge. [Perfil D10](../contratos/PERFIL-D10.md).

Próximo: D11: ampliar famílias verificáveis, testar variantes de linguagem em holdout e desenvolver esclarecimento por referência com evidências, sem inferir permissões.
