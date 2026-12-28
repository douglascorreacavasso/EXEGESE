# EXEGESE — Interpretador Universal de Comandos

**Versão candidata:** 0.1.0-d1.candidate.1 · 28/12/2026  
**Direção:** Douglas Corrêa Cavasso  
**Estado:** primeiro piloto funcional local em candidato, somente leitura, não homologado.

EXEGESE transforma intenções humanas, solicitações do BIM e tarefas do ÍMPETO em contratos de ação tipados, explícitos, verificáveis e independentes de sistema operacional. Ele compreende e prepara; não executa nem escolhe os objetivos globais.

- [Arquitetura e requisitos](documentos/ARQUITETURA.md)
- [Plano e testes](documentos/PLANO-DE-DESENVOLVIMENTO.md)
- [Integração entre os três programas](documentos/INTEGRACAO-TRIADE.md)
- [Perfil de execução D1](contratos/PERFIL-D1.md)
- [Evidência de testes D1](documentos/VERIFICACAO-D1.md)
- [Verificação D0](documentos/VERIFICACAO-D0.md)
- [Contrato compartilhado](contratos/CONTRATO.md)
- [Exemplo de instrução](exemplos/command.json)

Integrações planejadas: [ÍMPETO](https://github.com/douglascorreacavasso/-MPETO), [Executor Universal](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL), BIM, Gerente, CAIN e MOTRIZ. O contrato é compartilhado, não as bases de aprendizagem.

## Piloto D1

Gramática determinística PT-BR converte duas instruções em comandos tipados com capacidades, pré/pós-condições, verificador e chave estável; registra interpretações por escopo. Veja [núcleo](programa/exegese/core.py) e [instruções de reprodução](documentos/VERIFICACAO-D1.md).

Primeiros comandos e persistência; interpretação aberta, catálogo dinâmico, ambiguidade semântica, modelos locais e integração BIM/CAIN pendentes.
