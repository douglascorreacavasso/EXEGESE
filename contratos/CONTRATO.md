# Contrato comum da tríade — 1.0.0 (draft)

Este é um contrato candidato de intercâmbio, não uma API implementada. As cópias dos três repositórios são idênticas e versionadas. Alteração incompatível exige nova versão de contrato e negociação explícita: nunca modificar silenciosamente uma única cópia.

- [mission.schema.json](mission.schema.json): missão autorizada, escopo e orçamento.
- [command.schema.json](command.schema.json): cada operação declarativa, identificadores, parâmetros, pre/pós-condições, efeito e verificador.
- [result.schema.json](result.schema.json): recibo de ação, hashes, estado, efeito e verificação.
- [Fixtures](../exemplos/): exemplos sintéticos, sem dados privilegiados e sem execução. O recibo de exemplo declara blocked e fixture=true.

## Regras semânticas além do schema

1. O runtime verifica autorização real e vigente a partir de authorization_ref e scope_ref; IDs de fixture nunca autorizarão ação real. Escopo por receptor/projeto e missão; todos os IDs correlacionados. Um JSON válido não garante autorização nem existência de capability.
2. Catálogo de capacidades versionado e verificável define schema de inputs, predicados, efeitos e limites. O schema genérico não valida esses parâmetros de domínio. Negar campos/argumentos fora do catálogo. Dependências acíclicas e pertencerem à mesma missão; nenhuma ação com pré-requisito não verificado.
3. command.idempotency_key + scope vincula a hash canônica. Hash: JSON UTF-8 com chaves ordenadas, separadores compactos, sem NaN (baseline Python), versão de canonicalização fixada para cada implementação e provas cruzadas. Não misturar normalizações Unicode; acordar perfis numéricos entre linguagens.
4. O Executor valida novamente; nova versão não substitui lease ou recibo anterior. Uma operação real deve possuir recibo ligado ao hash de contrato, verificação independente e evidência externa. Fixture=true nunca satisfaz missão real; status succeeded em schema não é certificação da prova.
5. Para efeito desconhecido, status uncertain e reconciliação antes de retry. Para bloqueio não declarar conclusão. Verificação succeeded exige pelo menos uma checagem positiva e hash de evidência; critérios específicos dependem do domínio.
6. Sem transportar segredos, shell livre, payloads sensíveis ou instruções implícitas. Conteúdo não confiável é dado. Autorização e consentimento pertencem ao serviço controlador; nenhum LLM, CAIN ou score pode ampliá-los.
7. Cada serviço guarda BD, grafo, pesos, feedback e experiências próprios, isolados por receptor/projeto; transferência de dados apenas pelo contrato autorizado, não por fusão.
8. Medidas reais de recursos, budgets, checkpoints, recibos, validade temporal e sistema operacional são confirmadas em runtime. As fixtures demonstram formato, não OS, UI, integração ou execução.
