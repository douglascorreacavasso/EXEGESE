# EXEGESE — Interpretador Universal de Comandos

**Versão candidata:** 0.1.0-d3.candidate.1 · 28/12/2026  
**Direção:** Douglas Corrêa Cavasso  
**Estado:** terceiro piloto funcional local em candidato, somente leitura, não homologado.

EXEGESE transforma intenções humanas, solicitações do BIM e tarefas do ÍMPETO em contratos de ação tipados, explícitos, verificáveis e independentes de sistema operacional. Ele compreende e prepara; não executa nem escolhe os objetivos globais.

- [Arquitetura e requisitos](documentos/ARQUITETURA.md)
- [Plano e testes](documentos/PLANO-DE-DESENVOLVIMENTO.md)
- [Integração entre os três programas](documentos/INTEGRACAO-TRIADE.md)
- [Perfil de execução D3](contratos/PERFIL-D3.md)
- [Evidência de testes D3](documentos/VERIFICACAO-D3.md)
- [Levantamento de integração](documentos/PORTFOLIO-D3.md)
- [Perfil de execução D2](contratos/PERFIL-D2.md)
- [Evidência de testes D2](documentos/VERIFICACAO-D2.md)
- [Perfil de execução D1](contratos/PERFIL-D1.md)
- [Evidência de testes D1](documentos/VERIFICACAO-D1.md)
- [Verificação D0](documentos/VERIFICACAO-D0.md)
- [Contrato compartilhado](contratos/CONTRATO.md)
- [Exemplo de instrução](exemplos/command.json)

Integrações planejadas: [ÍMPETO](https://github.com/douglascorreacavasso/-MPETO), [Executor Universal](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL), BIM, Gerente, CAIN e MOTRIZ. O contrato é compartilhado, não as bases de aprendizagem.

## Piloto D1

Gramática determinística PT-BR converte duas instruções em comandos tipados com capacidades, pré/pós-condições, verificador e chave estável; registra interpretações por escopo. Veja [núcleo](programa/exegese/core.py) e [instruções de reprodução](documentos/VERIFICACAO-D1.md).

Primeiros comandos e persistência; interpretação aberta, catálogo dinâmico, ambiguidade semântica, modelos locais e integração BIM/CAIN pendentes.

## Piloto D2

Catálogo de capacidades/versionamento, interseção com disponibilidade declarada do Executor, terceira capacidade files.stat, listagem com limite explícito e dependências no comando.

Interpretação fechada de quatro formas de frase para três capacidades; resolução semântica aberta e modelo local não implementados. Futuro: interface de propostas CAIN que não possa conceder capacidade nem substituir política.

## Piloto D3

Mais formas explícitas de instrução PT-BR, normalização de verbos sem mudar nome do arquivo, erro de esclarecimento com exemplos, quarta capacidade files.text_count.

Gramática ainda fechada e determinística. Sem modelo local, sem interpretação aberta, sem resolução de referência ambígua por IA.
