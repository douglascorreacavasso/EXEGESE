# EXEGESE — telas D14
Maquetes estáticas desktop, não interface implementada. Três áreas principais + painel lateral. [Word com documentação integral](ARQUITETURA-D14.docx).
## Navegação e cobertura
| Área | Cobertura |
|---|---|
| Mesa de interpretação | Interpretação, catálogo contextual, intenção semântica e preview |
| Comandos e referências | Construtor de comandos, catálogo, ambiguidades, grafo semântico |
| Histórico e aprendizado | Histórico, aprendizado, laboratório de linguagem e rastreabilidade |
| Configuração semântica | Configurações e laboratório de linguagens |
## Mesa de interpretação
Traduzir uma solicitação em slots e visualizar contrato antes de autorizar o despacho.
![Maquete estática 1](diagramas/D14-tela-01.png)
- **Zonas:** Entrada e significado; Contrato proposto
- **Ações:** Validar, Copiar contrato. Proposta, não implementadas.
- **Fonte prevista:** interpret / Interpreter.translate, available e schema
- **Estados e exceções:** Em branco: validar indisponível; diagnóstico mostra dado ausente; tradução pronta não significa execução.
## Comandos e referências
Inspecionar DAG de comandos, resolver ambiguidades e conferir o catálogo.
![Maquete estática 2](diagramas/D14-tela-02.png)
- **Zonas:** DAG e candidatos; Resolver referência
- **Ações:** Selecionar, Revalidar. Proposta, não implementadas.
- **Fonte prevista:** objective, clarification, dag, reference, content_reference
- **Estados e exceções:** Nenhuma escolha automática; referência expirou/alterou: revalidar; catálogo incompatível: bloquear.
## Histórico e aprendizado
Consultar traduções, aliases ensinados, evidências e conflitos.
![Maquete estática 3](diagramas/D14-tela-03.png)
- **Zonas:** Histórico de interpretação; Detalhe e aprendizado
- **Ações:** Ver contrato, Revisar alias. Proposta, não implementadas.
- **Fonte prevista:** interpretations, LearningInterpreter, proof receipt
- **Estados e exceções:** Sem alias: lista vazia; alias conflitante: recusa; confirmação não altera autorização.
## Configuração semântica
Painel lateral da mesa; seleção de método e catálogo sem conceder capacidades.
![Maquete estática 4](diagramas/D14-tela-04.png)
- **Zonas:** Contexto mantido; Configuração e teste
- **Ações:** Cancelar, Validar configuração. Proposta, não implementadas.
- **Fonte prevista:** available, objective, LearningInterpreter; método futuro só visual
- **Estados e exceções:** Não expor credenciais; versão divergente bloqueia; método não suportado desativado.
