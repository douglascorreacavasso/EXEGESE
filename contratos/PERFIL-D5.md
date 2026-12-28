# Perfil D5 — metas textuais e aprendizado especializado

Mantidos schemas D0 e wire D4, sem mudança de versão; recursos novos são opcionais e locais.

## ÍMPETO
- Meta única files.locate_text, arguments {needle, min_count, max_candidates}: literal imprimível 1–80 caracteres sem aspas internas, min_count 1..1048576, max_candidates 1..49 e orçamento max_tasks >= 1+max_candidates. Exige files.list e files.text_count autorizados. Descoberta usa seed real D3, gera candidatos com files.text_count.observed (min_count=0 interno), avalia matches >= min_count e dispensa alternativas quando encontra. Zero/menos ocorrências é observação negativa; arquivo ilegível continua como falha. Limites D3 mantidos.
- Experiência: digest da meta textual = hash canônico do tipo de meta, literal e min_count; sem transferir aprendizado entre metas diferentes. Goals SHA-256 D4 preservados. Feedback e ranking por receptor/projeto/escopo e digest, revalidando recibos, sem nomes crus no banco de experiência.

## EXEGESE
- LearningInterpreter: banco de aliases separado, chave SHA-256 da expressão exata (strip) + partição receptor/projeto/escopo, guarda instrução canônica e digest do recibo. Apenas operador local chama teach(..., confirmed=True), instrução canônica deve produzir comando idêntico, recibo correlacionado e evidência compatível. Não sobrescreve gramática válida nem remapeia alias conflitante.
- Em erro ClarificationRequired, consulta alias exato; executa tradução normal da instrução ensinada, revalidando missão/catálogo/escopo. Permissão negada não vira alias. Worker D4 aceita learning_db opcional na configuração local; não há RPC para teach. Alias e texto canônico podem revelar contexto no banco local, não sincronizar segredo.
- Prova de ensino exige callback/operador confiável que obtenha recibo real; hash de envelope não é assinatura. Unitários incluem recibo sintético expressamente declarado para testar regras, integração ensina com recibo real.

## Executor
- Vínculo do literal e capacidade ao objetivo files.locate_text, além de validação independente de nome por recibo local do seed, limite, dependência e escopo.
- OperationalExecutor opt-in: banco separado de observações por recibo, partição receptor/projeto/escopo, capability/version, adapter e resultado, digest de comando/recibo/evidência. Somente wrapper de Executor real, falha comprovada conta como negativa, autorização negada não gera experiência. Lookup/replay deduplica. rank recebe lista explícita de alternativas autorizadas; suavização (hits+1)/(observações+2); não muda execução, não assume equivalência de capacidades. Worker local aceita learning_db opcional na config.
- Quatro bases de execução/planejamento e memórias especializadas permanecem locais e separadas (não fundir pesos, grafos ou dados); CAIN/BIM/MÉTIS, NN, Windows real e instalação física ainda pendentes.

## Provas e limites
123 unitários e integração D1–D5; laboratório Linux read_only. Não é autoaprendizado neural nem semântico abrangente, sem treino de Windows, sem agentes remotos, efeitos mutáveis ou controle irrestrito. O contrato de documentação exige que os fluxogramas e desenhos arquiteturais sejam incorporados visualmente nos documentos Word (.docx) em cada repositório, junto das fontes técnicas/Markdown. Diagrama deve distinguir implementado de planejado; revisar render e atualizar versão quando alterar arquitetura.
