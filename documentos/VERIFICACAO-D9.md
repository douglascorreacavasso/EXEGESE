# Verificação D9 — EXEGESE

Data: 28/12/2026; versão 0.1.0-d9.candidate.1. Linux/Python 3.12.16, arquivos temporários e bancos independentes. Não é homologação física.

## Resultado

52 testes próprios, 6 novos. Diagnóstico pronto coincide com prévia válida; lista campos faltantes e inválidos, detecta extras sem ecoar seus nomes, predicado desconhecido, catálogo ausente, seed ambíguo e orçamento insuficiente. Corrigir argumento sem capacidade não cria autorização. Missão permanece imutável e nenhum comando é emitido pelo diagnóstico.

Total conjunto: **201/201** (52 EXEGESE, 53 Executor, 96 integração; 20 novos), três regressões D0 de formato. A execução integrada usa os três candidatos irmãos e workers locais; nenhum CAIN/BIM real. Testes de API Windows usam double, não efeito nativo.

## Reprodução

Na pasta do repositório (os três repos candidatos devem estar lado a lado para integração):

```bash
PYTHONPATH=programa python -m unittest discover -s testes -p 'test_*.py'
python testes/test_contratos.py
```

## Limitações e promoção

Não há daemon de supervisão, cancelamento instantâneo de I/O, previsão de duração aprendida, adaptador Windows homologado, CAIN/Ollama real, BIM, CI remoto ou instalação física. Sem alteração contratual D0/D4, escrita em alvos ou merge. [Perfil D9](../contratos/PERFIL-D9.md).

Próximo: D10: ampliar famílias de objetivos e testar alternativas de esclarecimento com holdout; comparar exatidão de slots antes de qualquer modelo local; gate de nova missão permanece.
