# Levantamento da integração no portfólio — D3 (28/12/2026)

Consulta de código e documentação no GitHub, sem alterar os programas externos.

| Fonte fixada | Observação | Integração planejada |
|---|---|---|
| [CAIN server.py](https://github.com/douglascorreacavasso/CAIN/blob/98346ff39b085ac3a330559a832c376478271951/server.py), [README](https://github.com/douglascorreacavasso/CAIN/blob/98346ff39b085ac3a330559a832c376478271951/README.md), native_bridge.py | API loopback /api/create, /api/chat, /api/vision, /api/save, /api/archive. Chat explicitamente conversacional, criação procedural e SQLite cognitivo. Não localizado contrato dedicado a planos de missão nesses arquivos. | Novo adaptador receptor/escopo com proposta tipada, sem usar chat como executor. D3 tem porta local de ordenação de candidatos já descobertos; não chama o CAIN real. |
| [BIM Gerente](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/4f1a9ecf01880a7489296923299df8bf523bdda8/PROGRAMA/bat/bim_gerente.py) | Código tem fila de pedidos, controle de estado, regras, conferência de ações e montagem de pedidos. | BIM/Gerente mantém despacho, autorização e gestão de recursos; adaptador de missão e recibo precisa ser desenvolvido/revisado com o contrato da tríade. |
| [MOTRIZ README](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/b7d5206a0f1d61c960220101b72b2efe4ba90fc2/README.md) | Catálogo e avaliação de motores, programa desktop local. | Catálogo comprovado informa disponibilidade, não autorização; adaptadores só depois de validação. |

MÉTIS: pesquisa nominal na conta principal não identificou repositório com esse nome. Nenhuma API atribuída sem fonte.

## Diretriz do conector futuro

BIM/Gerente fornece missão autorizada, orçamento, contexto e recursos. ÍMPETO identifica a próxima necessidade, usa EXEGESE para tipar e Executor para agir, verifica evidências. Ao esgotar alternativas normais, consulta CAIN/MÉTIS por alternativas candidatas dentro do objetivo e das capacidades; nunca trata a resposta como comando. Para D3, um callback local recebe somente a lista de candidatos e devolve permutação validada. Evolução futura: envelope versionado com mission_id, receptor_id, project_id, capability/version, razão da falha, orçamento remanescente, propostas e evidências. Separar bancos, grafos, pesos, feedback e experiências por módulo e receptor. Integração experimental deverá usar fixtures e comparar baseline vs proposta sob orçamento igual antes de homologar.
