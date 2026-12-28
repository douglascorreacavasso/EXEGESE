# Verificação D0 — 28/12/2026

**Resultado local:** passou a validação de formato documental e contratos, não a execução dos programas.

- 3 JSON Schemas Draft 2020-12 validados, 3 fixtures válidas.
- 7 negativos de forma rejeitados: shell extra, ausência de autorização referenciada, timeout zero, orçamento inválido, sucesso sem prova, estado incerto com efeito contraditório e dependência duplicada.
- 3 hashes dos schemas conferidos pelo manifesto e correlação entre missão, comando, recibo sintético e escopo; hash canônica do comando verificada.
- O recibo fixture é bloqueado e sem execução. Não é homologação operacional.
- Cópias dos schemas e manifesto iguais entre os três projetos, verificadas byte a byte.
- Links locais Markdown/HTML e blocos de fluxograma conferidos sintaticamente; renderização Mermaid no GitHub não foi testada visualmente.
- Não há testes de SO, CPU, RAM, runtime, integração, ML, UI real ou instalação nesta rodada. Não declarar benefício nem autonomia geral.

Reprodução na raiz, com dependência jsonschema em testes/requirements.txt: python testes/test_contratos.py.
