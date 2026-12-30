# Perfil D16 — coerência de critérios e redução da fila

Candidato `0.1.0-d16.candidate.1`. Schemas mission/command/result/wire 1.0.0, catálogo, banco, API e maquetes D14 preservados. O validador puro de provas D15 permanece intacto.

## Regra conjunta
Critérios estáticos 1.0.0 formam um objetivo conjuntivo; não representam eventos temporais. Após validação de slots, o mesmo código puro `goal_logic.py` verifica incompatibilidades demonstráveis por caminho: tamanho exato/limite, SHA-256 exato divergente, limites inferiores de bytes necessários para contagens (literal UTF-8 sem sobreposição). Não garante satisfatibilidade, estabilidade do arquivo ou autenticidade. Preserva ordem e IDs; não funde critérios.

- ÍMPETO: plan recusa antes do registro; _settle reduz prova, parada e dependências sem consumir nova etapa de despacho. Descoberta não materializa outra onda após stop/prazo; fase não resolvida permanece recuperável. Comprovado antes do stop mantém match/exhausted; lista vazia tardia não prova esgotamento no prazo.
- EXEGESE: diagnose_objective informa contradictory_criteria após slots válidos e preview_objective recusa a prévia estática. Tradução isolada e outras prévias mantidas.
- Executor: StaticGrants opt-in rejeita meta contraditória independentemente dos outros processos, antes da abertura de raiz/database. Perfil não estrito mantido.

Sem nova capacidade, autorização, integração, tela, modelo ou migração. Registros antigos não são reescritos; replanejar critérios antigos incompatíveis será recusado. Cancelamento da carteira segue o protocolo próprio; correção D16 concentra-se em Impeto.run. Sem homologação Windows/BIM/CAIN.
