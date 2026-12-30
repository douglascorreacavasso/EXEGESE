# EXEGESE — arquitetura lógica D20

29/12/2026. Candidato `0.1.0-d20.candidate.1`.

Traduzir informação válida para um contrato tipado; informar erro permanente de argumentos em vez de simular falha de transporte. A distinção impede que a carteira espere desnecessariamente por um pedido que precisa ser corrigido.

## Decisão e invariantes

| Regra | Decisão |
|---|---|
| Argumento inválido | ValidationError, ValueError, TypeError e KeyError retornam invalid sem dados; nenhum contrato inválido é persistido. |
| Ambiguidade e política | ClarificationRequired retorna clarify; recusa de política retorna denied. Não criar autorização a partir de interpretação. |
| Indisponibilidade | Falha de recurso local (PermissionError com errno) ou erro inesperado continua unavailable; nunca fingir confirmação. |

## Fluxo de decisão

![Fluxo D20](diagramas/D20-logica.png)

Fontes [DOT](diagramas/D20-logica.dot) e [Mermaid](diagramas/D20-logica.mmd).

## Aceitação e homologação

397/397 testes locais (384 anteriores + 13 novos); dez dos treze casos falhavam na D19. Três verificações D0 de formato também aprovadas. 99/99 testes (96 anteriores + 3 novos); 2/3 casos novos não passavam na D19.

Ensaio real IPC: nove critérios estáticos, sete capacidades de leitura, uma semente de listagem. Aprovação explícita; pausa com três tarefas concluídas, reabertura de SQLite, retomada até nove; nove traduções, nove recibos e nove registros de journal; nova retomada não repete trabalho; arquivo intacto. Serviço de relógio D12: finished / 1 poll / completed / 1 passo reservado.

| Perfil | Resultado |
|---|---|
| IPC real, perfil estático | 9 critérios / 7 capacidades; 3 + 6 ticks; 9 provas; sem replay. |
| Serviço por relógio | Lab D12: finished, 1 poll, completed, 1 reserva. Não é daemon instalado. |
| Portabilidade e integrações | Windows recusado neste host; macOS, BIM e CAIN não homologados. |
| Interface | D14: telas desenhadas; APIs de domínio testadas, GUI pendente. |

## Correspondência das telas D14 e API real

| Área desenhada | Backend existente |
|---|---|
| Mesa de interpretação | interpret, translate, available; IDs e dependências inválidos recusados. |
| Comandos e referências | objective, clarification, dag, reference; diagnóstico pronto no ensaio D20. |
| Histórico e aprendizado | interpretations, LearningInterpreter; uma tradução válida persistida uma vez. |
| Configuração semântica | available e catálogo filtrado; não concede capacidade. |

Nenhuma tela implementada nesta rodada; manter maquetes e contratos D14.

## Limites e próximo gate

Linux/POSIX de laboratório, não instalação homologada. Sonda Windows nativa recusada neste host (exit 2, executed=false, homologated=false); macOS, Windows real, BIM e CAIN reais não homologados. Sandbox permanece API separada, não RPC. Maquetes D14 não são GUI funcional. Sem expansão de efeitos, APIs, capacidades, esquema ou bancos; sem migração nem alteração de histórico terminal. Hash não é assinatura nem prova contra adulteração arbitrária do banco.

Confirmar tradução e diagnóstico com solicitações reais de BIM, mantendo o contrato tipado.

Código: worker.py: handle (ValidationError); wire.py: correlated (inalterado). Testes: `testes/test_interpretador_d20.py`.
