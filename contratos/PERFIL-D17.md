# Perfil D17 — continuidade diante de indisponibilidade

Candidato `0.1.0-d17.candidate.1`. Schemas 1.0.0 mission/command/result/wire, catálogo, API, bancos, maquetes D14 e validadores D15/D16 preservados.

- EXEGESE e Executor: PermissionError com errno do SO que escapa da operação retorna unavailable; política explícita sem errno retorna denied. Outros códigos existentes mantidos. Falha de observação que gera recibo do Executor mantém semântica D15. Sem dados no erro.
- ÍMPETO: falha temporária ao traduzir conserva pending e não consome tentativa de execução; lookup indisponível conserva dispatching e não repete ação. Motivo persistido, cada tarefa afetada deferida uma vez por chamada; aptas independentes podem continuar dentro do quantum. Lookup None correlacionado ainda permite replay read-only limitado; erro de replay não apaga incerteza anterior. Despacho anterior sem comando persistido fica uncertain.
- Carteira D8: reserva consumida continua consumida e é finalizada deferred se o relatório pausado contém motivo temporário. Excluir a missão da seleção no restante daquela chamada; outras continuam. Carteira legada registra deferimento e avança cursor. Próxima chamada autorizada permite nova consulta. Preserva saldo, prazo e políticas; não reabre estados terminais.
- Cliente IPC: erro de lançamento vira indisponibilidade; dependências exigem lista/tupla; diagnóstico D16 aceita contradictory_criteria apenas com índices recomputados, não inventa autoridade.

Sem novo estado, schema, capacidade, tela, instalação, retry ilimitado, migração de históricos ou homologação Windows/BIM/CAIN. Indisponibilidade não prova recuperabilidade. Fluxo de cancelamento D16 mantido.
