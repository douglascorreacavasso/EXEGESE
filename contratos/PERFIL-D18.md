# Perfil D18 — prova persistida, identidade e consistência

Candidato `0.1.0-d18.candidate.1`. Contratos 1.0.0 mission/command/result/wire, provas D15, lógica D16, política D17 e maquetes D14 preservados.

- ÍMPETO: a redução por prova confirmada da descoberta é a mesma no loop e no cancelamento ocioso autorizado. Sob a transação do cancelamento, antes de alterar estados por stop, decidir match ou esgotamento/bloqueio já demonstrados; não abrir novas ondas. Se existir proprietário, preservar até liberação ou confirmação de encerramento com lease expirada. Não reabrir históricos terminais.
- Relatório de missão usa snapshot SQLite (SAVEPOINT, inclusive em transação existente); a carteira apresenta deferimento apenas para missão não terminal, sem alterar reservas. Não existe snapshot comum entre bancos.
- EXEGESE: ensino explicitamente confirmado grava por INSERT OR IGNORE e compara instrução realmente armazenada na mesma transação; conflito não é sucesso; replay idêntico preserva prova.
- Executor: lookup consistente devolve None só quando não há chave nem tarefa registrada. Chave alternativa/múltiplos recibos da tarefa são invalid; replay ambíguo recusado. Dependência com mais de um recibo válido é denied. Não corrige banco nem concede autorização alternativa.

Sem migração, API, capacidade, estado, tela, daemon ou homologação Windows/BIM/CAIN. Interrupção simulada e real de processo em laboratório, não homologação integral.
