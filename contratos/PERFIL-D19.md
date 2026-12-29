# Perfil D19 — coerência de recibos e evidência

Candidato `0.1.0-d19.candidate.1`; catálogo, schemas 1.0.0 e bancos preservados. Atualização idêntica de proof.py nos três receptores, hash registrado no MANIFEST-D19.

- Cronologia declarada: started_at ≤ ended_at, comparando instantes com fuso; precisão decimal integral quando timestamps coincidem nos microssegundos. Não autentica relógio, não comprova prazo da missão.
- Recebimento sem prova no piloto: status não succeeded, effect_status none/unknown, evidence ausente, verification diferente de passed, sem hash nem checks. Recibo contraditório não é confirmação.
- ÍMPETO: entrada IPC e classificação verificam a prova comum. Retorno incoerente é uncertain (sem prova aceita); dependentes bloqueadas. Falha efetiva coerente continua failed; prazo D15 permanece avaliado localmente.
- EXEGESE: ensino e referências/fingerprint compartilham validação. Critérios, identidade, catálogo e confirmação pré-existentes mantidos. Prova invertida não alimenta aprendizado/referências.
- Executor: validar cronologia antes do INSERT e em lookup/replay/predecessor. Recusar contraditório sem observar novamente para reparar; telemetria usa prova positiva completa ou falha conhecida sem prova. Unknown não é falha.
- Sem mudança de schema, autorização, operação, tela ou capacidade. Não migra registros, não reabre estado terminal, não garante relógio civil sincronizado ou identidade física; Windows/BIM/CAIN sem homologação.
