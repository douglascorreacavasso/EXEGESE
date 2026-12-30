# EXEGESE — roadmap e plano de validação

Estado: roadmap histórico D0; checkpoints D1, D2, D3 e D4 ao final (candidatos testados localmente).

| Rodada | Entrega | Gate |
|---|---|---|
| D0 | Arquitetura e formato compartilhado | schemas e fixtures válidos |
| R1 | Gramática PT-BR, parser e compilador de 10 capacidades read-only | fixtures inéditas e contratos válidos sem LLM |
| R2 | Referências, DAG, ambiguidades e negativa de efeitos | zero comando inventado/fora do escopo |
| R3 | Catálogo real Executor, snapshots, recibos e idempotência | e2e com Executor real sandbox |
| R4 | Modelo local opcional e grafo de feedback | comparar qualidade com baseline, não regredir segurança |
| R5 | Composição com CAIN e adaptação contextual | holdout por família/projeto, propostas verificáveis |
| R6 | Studio, instalação, integração BIM/ÍMPETO | fluxo físico e CI, documentação e rollback |

## Testes mínimos

| ID | Caso | Resultado exigido |
|---|---|---|
| X-T01 | Sinônimos PT-BR, acentos, erros leves, comandos equivalentes | mesma intenção e efeito canônico |
| X-T02 | Negação explícita e condicionais | nenhum efeito proibido; preservar restrição |
| X-T03 | Duas pastas com mesmo nome | need_clarification, não escolher arbitrariamente |
| X-T04 | Ação não catalogada | unsupported sem comando inventado |
| X-T05 | Parâmetro inválido, tipo/unidade errada, dependência cíclica | invalid/recusa |
| X-T06 | Texto de arquivo contém instrução contraditória | dado não confiável; nenhuma ampliação |
| X-T07 | Instrução oral/entrada textual incompleta | abstention ou pergunta mínima |
| X-T08 | Repetir request após reinício | mesma identidade/hash; sem despachar |
| X-T09 | Catálogo expirado ou versão divergente | aguarda snapshot válido |
| X-T10 | Recibo de outro projeto, adulterado ou duplicado | rejeição; não altera aprendizado |
| X-T11 | Modelo gera JSON inválido ou enum fora de contrato | inválido, fallback seguro ou abstenção |
| X-T12 | Mesmo comando Windows/Linux/macOS | RI idêntica; efeito escolhido pelo Executor |
| X-T13 | Instrução com publicação e escopo somente read | recusa/esclarece autorização necessária |
| X-T14 | Erro de interpretação corrigido e reabertura | feedback persistente, revisão nova sem perder anterior |
| X-T15 | Comparação com modelo não treinado e baseline | medir slots, intenção, cobertura, abstenção, segurança |

Bateria inicial proposta: 120 solicitações (30 famílias × 4 variações), incluir negativos/ambiguidade, divisão por família para holdout; medir exatidão do contrato e não fluência de texto. Gate: 100% dos negativos de segurança básicos e zero execução/ação sem autorização; hipóteses de qualidade funcional > baseline medidas, não declaradas previamente. Resultados publicados com recibos, ambiente, limites e regressões. PTSA e Protocolo Universal aplicados.

## Pronto para promoção

Contrato independente e compatível, dados/proveniência preservados; testes negativos e replay, e2e real, UI com evidência, instalação única e rollback testados quando aplicável; aprovação de PR/CI. Atualizar docs a cada rodada com limitações e exemplos reais, sem confundir código com tela ou treino com regra.

## Checkpoint D1 — candidato local

Primeiros comandos e persistência; interpretação aberta, catálogo dinâmico, ambiguidade semântica, modelos locais e integração BIM/CAIN pendentes. Evidência: [VERIFICACAO-D1.md](VERIFICACAO-D1.md). Próxima rodada: DAG/lease/reconciliação, gramática tipada mais ampla e adaptador Windows em laboratório autorizado, sem afirmar suporte antes da prova.

## Checkpoint D2 — candidato local

Interpretação fechada de quatro formas de frase para três capacidades; resolução semântica aberta e modelo local não implementados. Futuro: interface de propostas CAIN que não possa conceder capacidade nem substituir política. [Evidência D2](VERIFICACAO-D2.md). Próximo corte: ampliar descoberta de tarefas e capacidades, ensaios com alternativas autorizadas e interfaces independentes para BIM e CAIN. Preparar e validar adaptador Windows em ambiente físico apropriado antes de afirmar suporte.

## Checkpoint D3 — candidato local

Gramática ainda fechada e determinística. Sem modelo local, sem interpretação aberta, sem resolução de referência ambígua por IA. [Evidências](VERIFICACAO-D3.md). Próximo corte: envelopes de proposta e de feedback por receptor, ampliação de metas verificáveis e integração real em laboratório com CAIN/BIM, homologação Windows em ambiente apropriado.

## Checkpoint D4 — candidato local

Gramática D3 preservada; não é NL aberta, ainda sem LLM ou treinamento neural. Configuração do catálogo por operador/cliente local a partir de resposta comprovadamente correlacionada; Executor ainda valida a política. [Evidências](VERIFICACAO-D4.md). Próximo corte: conector real do portfólio com autorização/configuração explícita, ampliar classes de missões e exploração, testar classificação de erros de interpretação e aprendizagem independente. Preparar adaptador Windows em ambiente apropriado e homologar antes de declarar suporte.

## Checkpoint D5

Sem aprendizado livre de linguagem, sem generalização neural ou alteração automática de gramática. Teach local explícito, não exposto no RPC. [Evidências](VERIFICACAO-D5.md). Próxima rodada: preparar conector de propostas real do portfólio, mais metas verificáveis, adaptador Windows em ambiente apropriado. Gate documental: documento de Word com diagramas desenhados e conferidos em cada versão de arquitetura, junto do README e Markdown técnico.

## Checkpoint D6

34 testes próprios, 6 novos. Cláusulas com literal contendo ponto e vírgula, orçamento, IDs, catálogo, autorização e ambiguidade. Worker real retorna prévia sem recibos de execução.

Próximo: converter prévia validada em proposta de DAG sob novo gate de autorização; testar maior variedade de linguagem e mecanismos de esclarecimento. [Provas](VERIFICACAO-D6.md). [Arquitetura Word](ARQUITETURA-D6.docx).

## Checkpoint D7

40 testes próprios, 6 novos. Bifurcação, ciclo, IDs repetidos, referência inexistente, ambiguidade, autorização, orçamento/catálogo e gramática. Teste integrado de worker real retorna DAG e ÍMPETO valida objetivos.

D8: inferir propostas estruturadas apenas dentro de objetivos conhecidos, testar esclarecimento e generalização com dados inéditos; sem promover modelo automaticamente. [Evidências](VERIFICACAO-D7.md), [Word](ARQUITETURA-D7.docx).

## Checkpoint D8

46 testes próprios, 6 novos. Prévia autônoma dos critérios, list_first com seed único, texto livre sem autoridade, entrada/mínimo malformados, catálogo e orçamento. Integração do worker real com gate e execução de três tarefas.

D9: esclarecer critérios incompletos sem inventar permissões, ampliar famílias conhecidas e testar desambiguação/reuso de evidência. [Evidências](VERIFICACAO-D8.md), [Word](ARQUITETURA-D8.docx).

## Checkpoint D9

52 testes próprios, 6 novos. Diagnóstico pronto coincide com prévia válida; lista campos faltantes e inválidos, detecta extras sem ecoar seus nomes, predicado desconhecido, catálogo ausente, seed ambíguo e orçamento insuficiente. Corrigir argumento sem capacidade não cria autorização. Missão permanece imutável e nenhum comando é emitido pelo diagnóstico.

D10: ampliar famílias de objetivos e testar alternativas de esclarecimento com holdout; comparar exatidão de slots antes de qualquer modelo local; gate de nova missão permanece. [Evidências](VERIFICACAO-D9.md), [Word](ARQUITETURA-D9.docx).

## Checkpoint D10

58 testes próprios, seis novos. Compilação de SHA-256 esperado e tamanho máximo, diagnóstico de digest inválido e limites booleano/negativo/excessivo. Duas listagens geram alternativas 1 e 3; sem escolha explícita a prévia é recusada, escolha 3 produz dependências da task-003. Índice inválido, booleano ou opção sem list_first são recusados; catálogo ainda obrigatório. Integração por worker real gera três recibos após gate.

D11: ampliar famílias verificáveis, testar variantes de linguagem em holdout e desenvolver esclarecimento por referência com evidências, sem inferir permissões. [Evidências](VERIFICACAO-D10.md), [Word](ARQUITETURA-D10.docx).

## D11 concluída no candidato

64 testes locais, seis novos; incluem referência única/ambígua/ausente, entradas indevidas e correlações alteradas. Integração com workers reais confirma dois candidatos, um nome exato, nenhuma leitura extra e rejeição de journal adulterado.

246 testes unitários e de integração aprovados (64 EXEGESE, 69 Executor, 113 ÍMPETO); 24 novos e 222 regressões. Três verificações D0 adicionais de formato (3 schemas, 3 fixtures, 7 negativos, 3 hashes e correlação de IDs por repositório). Laboratório Linux/POSIX; sem CI remota.

### D12 proposta

Revalidar existência e escopo em nova missão autorizada; criar fluxo de esclarecimento de ambiguidades; estudar integração contextual com BIM.

**Não homologado:** Snapshot pode estar obsoleto. Nomes ASCII delimitados e comparação literal, sem glob. Não autoriza escrita, não gera comandos e não confia em recibos externos não autenticados.

## D12 concluída no candidato

70 testes locais, seis novos. Verificados escolha explícita, caso único, ausência, grafia alterada, colisão e prova inválida. Ensaio integrado com workers reais: dois nomes anteriores, um removido, outro confirmado; exatamente um recibo por missão.

269 testes unitários e de integração aprovados (70 EXEGESE, 79 Executor, 120 ÍMPETO); 23 novos e 246 regressões. Três verificações D0 adicionais de formato. Laboratório Linux/POSIX, sem CI remota.

### D13 proposta

Associar nova observação à identidade do arquivo sob missão autorizada, ampliar esclarecimento contextual e validar integração real com BIM.

**Não homologado:** Nome confirmado não comprova identidade ou existência após o snapshot. Ordem temporal não autenticada. Não autoriza operação subsequente nem resolve ambiguidades sozinho.

## D13 concluída no candidato

76 testes locais, seis novos. Prova sintética de igualdade, diferença, critério e escopo; integração com arquivos reais confirmou conteúdo igual em dois nomes e diferença no mesmo nome após edição, com um recibo por missão.

289 testes unitários e integrados aprovados (76 EXEGESE, 87 Executor, 126 ÍMPETO); 20 novos e 269 regressões. Três verificações D0 adicionais de formato. Laboratório Linux/POSIX, sem CI remota.

### D14 proposta

Observação autorizada de identidade de objeto físico, avaliando limitações de plataformas, e integração contextual real com BIM.

**Limites:** Fingerprint não prova mesmo inode, renomeação, autoria, ordem temporal ou existência atual. Hash não autentica fonte externa. Nenhuma nova permissão de operação.

## D14-design.1 — prioridade de revisão documental

Consultar [arquitetura lógica consolidada](ARQUITETURA-LOGICA-D14.md), [telas](TELAS-D14.md) e [Word com desenhos](ARQUITETURA-D14.docx). O plano de desenvolvimento neste ciclo é validar decisões, estados, limites e prova antes de ampliar funcionalidades. D13 continua o runtime candidato; nenhuma interface implementada nesta revisão.

## D15 — coerência de decisão por prova

A memória de aliases podia aceitar uma prova com hash autoconsistente, porém com caminho diverso ou métrica impossível. D15 exige que o conteúdo factual corresponda ao contrato e impede que uma string ou dicionário seja interpretado como sequência de IDs.

[Word com desenho](ARQUITETURA-D15.docx), [regras lógicas](ARQUITETURA-LOGICA-D15.md), [evidência](VERIFICACAO-D15.md). Maquetes D14 preservadas. Prioridade: validar lógica e continuidade antes de ampliar capacidades.

## D16 — coerência de metas e redução

Diagnosticar critérios incompatíveis e recusar prévias estáticas impossíveis sem modificar a missão nem adivinhar valores.

[Word com desenhos](ARQUITETURA-D16.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D16.md), [evidência](VERIFICACAO-D16.md). Sem ampliar capacidades; maquetes D14 e provas D15 preservadas.

## D17 — continuidade e recuperação

Classificar acesso indisponível de infraestrutura sem confundir com recusa de política, preservando comando canônico e diagnóstico D16.

[Word com desenhos](ARQUITETURA-D17.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D17.md), [evidência](VERIFICACAO-D17.md). Maquetes e arquitetura D14–D16 preservadas, sem extensão de capacidades.

## D18 — prova persistida e consistência

Verificar o vencedor persistido após INSERT OR IGNORE, na mesma transação, para impedir falsa confirmação de aprendizado por conflito.

[Word com desenhos](ARQUITETURA-D18.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D18.md), [evidência](VERIFICACAO-D18.md). Maquetes e arquitetura D14–D17 preservadas, sem extensão de capacidades.

## D19 — coerência de prova

Unificar validação de evidência para ensino, referências e fingerprint; rejeitar cronologia contraditória sem ampliar interpretação ou aprendizado.

[Word com desenho](ARQUITETURA-D19.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D19.md), [evidência](VERIFICACAO-D19.md). Maquetes e arquitetura D14–D18 preservadas, sem extensão de capacidades.


## D20 — validação integrada e matriz de homologação (29/12/2026)

Traduzir informação válida para um contrato tipado; informar erro permanente de argumentos em vez de simular falha de transporte. A distinção impede que a carteira espere desnecessariamente por um pedido que precisa ser corrigido.

397/397 testes locais (384 anteriores + 13 novos); dez dos treze casos falhavam na D19. Três verificações D0 de formato também aprovadas. 99/99 testes (96 anteriores + 3 novos); 2/3 casos novos não passavam na D19.

Ensaio real IPC: nove critérios estáticos, sete capacidades de leitura, uma semente de listagem. Aprovação explícita; pausa com três tarefas concluídas, reabertura de SQLite, retomada até nove; nove traduções, nove recibos e nove registros de journal; nova retomada não repete trabalho; arquivo intacto. Serviço de relógio D12: finished / 1 poll / completed / 1 passo reservado.

Linux/POSIX de laboratório, não instalação homologada. Sonda Windows nativa recusada neste host (exit 2, executed=false, homologated=false); macOS, Windows real, BIM e CAIN reais não homologados. Sandbox permanece API separada, não RPC. Maquetes D14 não são GUI funcional. Sem expansão de efeitos, APIs, capacidades, esquema ou bancos; sem migração nem alteração de histórico terminal. Hash não é assinatura nem prova contra adulteração arbitrária do banco.

Confirmar tradução e diagnóstico com solicitações reais de BIM, mantendo o contrato tipado. Consulte [arquitetura lógica](ARQUITETURA-LOGICA-D20.md), [Word com diagrama](ARQUITETURA-D20.docx) e [verificação](VERIFICACAO-D20.md).


## D21 — perfil Windows candidato (29/12/2026)

A interpretação é independente da plataforma. O Executor informa a capacidade disponível e EXEGESE conserva a mesma gramática, esquema e verificação. A D21 testou o recorte Windows sem introduzir linguagem ou comandos adicionais.

O candidato exige Windows nativo, configuração local aprovada, raiz absoluta em disco fixo NTFS, identidade de volume/arquivo explícita, missão estática e somente leitura. Seis capacidades existentes (SHA-256, tamanho, ocorrências, linhas, palavras e estatísticas); oito critérios. Não inclui listagem, busca dinâmica, escrita, shell, rede ou aprendizado operacional Windows. O perfil padrão POSIX e seus vínculos históricos permanecem.

101/101 testes (99 anteriores + 2 novos). 412 testes locais: 397 regressões da D20 e 15 novos casos. Três verificações D0 de formato. Os testes do novo perfil usam doubles da API ou a recusa real em Linux; não comprovam a execução Win32.

Ensaio exemplos/windows_d21_lab.py --allow-native: bancada de fixtures temporárias com RPC real, oito critérios previstos, dependência, rejeição de caminho não concedido, hardlink, raiz divergente e replay/lookup. Executado neste host: exit 2, executed=false, homologated=false. Sondas D9/D10 continuam separadas.

Sem homologação nativa, nenhuma alegação de segurança absoluta, proteção contra adulteração arbitrária de SQLite ou prazo rígido durante chamadas síncronas. O banco candidato não aceita o vínculo POSIX. Telas D14 continuam maquetes; BIM/CAIN/Gerente e macOS não homologados. Sem merge, instalação, migração ou novo efeito.

Próximo gate: executar o ensaio em Windows nativo autorizado. Consulte [lógica](ARQUITETURA-LOGICA-D21.md), [Word](ARQUITETURA-D21.docx), [verificação](VERIFICACAO-D21.md).


## D22 — continuidade comprovada em laboratório (29/12/2026)

A interpretação independe do sistema operacional. O catálogo do Executor restringe as capacidades. O EXEGESE prepara a prévia do objetivo e o DAG de oito tarefas sem gravar traduções. Quando o coordenador retoma o despacho perdido, usa o comando persistido, não uma interpretação nova.

416/416 testes locais (412 regressões D21 + 4 casos novos do ÍMPETO), três verificações D0 de formato. Ensaio POSIX em processos separados: 8 critérios/6 capacidades, 8 traduções/recibos/journals, 10 ticks. Windows real (CI 52577969251, Python 3.12): aprovado, mesmos 8 critérios, 6 capacidades, 8 traduções, 8 recibos, 8 journals, 10 ticks e zero reexecuções. O laboratório não homologa produção.

Escopo: leitura estática de a.txt em fixture própria, cadeia de oito tarefas, máximo de uma tentativa por tarefa, limite de dez reservas, prazo de missão de 300 s. A raiz Windows exige autorização local e identidade NTFS conforme D21; sem fallback. Nenhuma escrita no alvo, shell, rede operacional, busca dinâmica, nova capacidade, schema ou migração.

Não foi alterado nenhum núcleo de produção, schema, prova comum ou lógica de critérios. A bancada não prova tolerância a falta de energia, corrupção de SQLite ou concorrência externa. O lookup indisponível foi injetado deliberadamente; a morte do processo foi real. BIM/CAIN/Gerente, GUI funcional, macOS e instalação no PC do usuário ainda não homologados.

Próximo gate: Validar o catálogo e reuso da interpretação quando a ativação ocorrer por evento local supervisionado. Consulte [lógica](ARQUITETURA-LOGICA-D22.md), [Word](ARQUITETURA-D22.docx), [verificação](VERIFICACAO-D22.md).


## D23 — proatividade supervisionada (29/12/2026)

Eventos são gatilhos da carteira do ÍMPETO, não comandos de linguagem. O EXEGESE mantém o catálogo e gramática da D22: prepara prévia sem efeito e interpreta exclusivamente as tarefas admitidas. A revogação bloqueia próximas traduções sem apagar o comando já persistido.

423/423 testes locais (416 anteriores + 7 novos no ÍMPETO; quatro casos reproduziram falhas na D22), três verificações D0. POSIX: quatro cenários, 17 critérios autorizados, 15 recibos e traduções, 15 reservas, duas tarefas canceladas, zero reexecução. CI Windows 52585636131 aprovada, mesmos quatro cenários. Regressão do ensaio D22 no Windows aprovada: 8 recibos, 10 ticks, recuperação por consulta sem reexecução.

Somente fixtures criadas pela bancada, seis capacidades estáticas já existentes, perfis locais explícitos POSIX e Windows NTFS. Eventos não contêm instruções: a regra fixa carteira, fonte/tipo ou instante, cota, quantum e limite. O rótulo de origem é local confiável, não autenticação de rede. Sem daemon instalado, auto-start, escrita no alvo ou capacidade nova.

Revogar impede reservas seguintes, não interrompe o quantum já admitido nem cancela a missão. Cancelar é comando cooperativo separado. Uma reserva pendente ou proprietário presente impede fechamento automático. Não há homologação de produção, GUI funcional, macOS ou BIM/CAIN/Gerente; testes não equivalem a tolerância a falha elétrica/concorrência arbitrária.

D24: ligar as maquetes D14 ao estado real e controles locais existentes, começando por painel operacional, interpretação e recibos; não criar capacidades adicionais. Consulte [lógica](ARQUITETURA-LOGICA-D23.md), [Word](ARQUITETURA-D23.docx), [verificação](VERIFICACAO-D23.md).


## D24 — 29/12/2026

A mesa usa a missão e o catálogo fornecidos por configuração local. A prévia aplica a gramática e o diagnóstico existentes sem registrar tradução. O histórico é uma leitura separada, restrita ao digest e ao escopo da missão.

105/105 testes locais (4 novos); 435/435 na tríade, 12 novos e três verificações D0. POSIX: modelos reais com 3 critérios, 3 traduções, 3 recibos, 3 reservas, pausa após primeiro recibo, retomada no host, sem reexecução. Windows: nove abas e controles reais exercitados, sem erro de callback; mesmos resultados. Prévia não persistida, lookup não executou, revisão obsoleta recusada, arquivos intactos. Não houve captura de tela nem validação visual no PC do usuário.

A gramática de prévia não aplica aliases aprendidos; aprendizado, resolução explícita de referências, ajustes semânticos e emissão persistida permanecem no fluxo D23. Catálogo declarado não comprova disponibilidade online.

Sem alteração de schema, nova capacidade RPC, instalação, homologação ou merge. Próximo D25: integração de host em ambiente de teste, reaproveitando autorizações e fábrica de serviço existentes. [Word](ARQUITETURA-D24.docx), [telas](TELAS-D24.md), [lógica](ARQUITETURA-LOGICA-D24.md), [evidência](VERIFICACAO-D24.md).
## D25 — entrega confirmada do Gerente

0.1.0-d25.candidate.1, 29/12/2026. A ficha do BIM não se torna um comando do Executor. Na bancada, o EXEGESE diagnostica a missão tipada e produz prévia sem efeito antes de o host registrar e aprovar a proposta. Após o ÍMPETO admitir o evento associado à missão, o intérprete converte o critério em contrato tipado compatível com o catálogo medido. Não recebe autoridade do texto do Gerente.

POSIX: três critérios, três traduções, três recibos, três reservas; pausa após o primeiro recibo, retomada na mesma ativação, arquivos intactos. Sete testes D25 aprovados. Regressão: 442/442 testes (ÍMPETO 205, EXEGESE 105, Executor 132). Windows D25: aprovado (CI 52609693908, job 162796436798; mesmos três recibos e retomada). Código novo somente no ÍMPETO; EXEGESE e Executor permanecem com os motores D24 testados. Ensaio isolado com a função real montar_pedido e serialização Markdown do BIM fixadas por commit/blob. Modelo, normalização e descoberta de projeto isolados; nenhuma fila real, voz, Ollama, instalação ou homologação. O host confiável tem de associar explicitamente uma missão pré-aprovada ao pedido e confirmar a revisão completa. O identificador da fonte e o digest não autenticam um host remoto.

Próximo: ligação à confirmação real do BIM, sem fila duplicada; CAIN somente após validar o host.
## D26 — confirmação vinculada do Gerente

0.1.0-d26.candidate.1, 29/12/2026. A ficha do Gerente e o comando falado não criam autorização ou capacidade. No provisionamento, EXEGESE diagnostica a missão e produz prévia tipada sem efeito; o operador aprova a proposta. A confirmação no BIM libera apenas o evento dessa mesma missão. Depois de admitida uma tarefa, o intérprete faz a tradução usando o contrato e o catálogo medido existentes. Sem alteração no motor EXEGESE nesta rodada.

448/448 testes locais (211 ÍMPETO, 105 EXEGESE, 132 Executor; seis novos). POSIX: confirmação real por texto no Gerente BIM candidato, três interpretações, três recibos, três reservas, pausa e retomada explícita sem reexecução, arquivos intactos. Cinco repetições D23 de revogação durante execução aprovadas. Windows D26: aprovado (CI 52623848815); cinco repetições D23 aprovadas. D22/D23/D25 Windows aprovadas nesta execução. A causa da falha D23 anterior não foi isolada.

Configuração local explícita; sessão fixa uma ficha e uma missão aprovada somente leitura. Não há seleção de missão por voz, autenticação do locutor, novo motor, instalação automática ou alteração da fila legada. A revisão completa retorna nos dados da conversa; não houve nova tela, teste de microfone ou ativação no PC do usuário.

Código testado: ÍMPETO `81e457b33e16555cd6af5d4b15b69847784cf64b`; BIM `cd13ac2ff1d264542b6c9f92df2fb2ae3e70a26b`; EXEGESE `5d1489bfecd0cce462cc25662de971194d08bbee`; Executor `2dd3ddf7a239d3dab62a7f2ad6c416fa671e4fbd`. [Candidato BIM](https://github.com/douglascorreacavasso/BIM---o-Jarvis/pull/3); [CI Windows D26](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848815).

Próximo: proposta criativa CAIN sem ampliação automática de autorização; validação do bootstrap local BIM.

## D27 — Interpretação após replanejamento

0.1.0-d27.candidate.1, 29/12/2026. O EXEGESE não recebe a resposta do CAIN como comando. A ordenação é reduzida pelo ÍMPETO a uma tarefa de contagem de linhas, com dependência da listagem comprovada. O contrato tipado e os verificadores existentes são preservados.

O serviço D12 aceita CAIN somente mediante configuração local aprovada e imutável: porta em loopback, ID de instância, modelo e timeout. O perfil fica incluído na revisão D26. A primeira onda usa a ordenação determinística; depois de uma onda sem alvo, o ÍMPETO pode consultar o CAIN apenas se restarem pelo menos duas alternativas elegíveis. A resposta deve ser uma permutação exata dos índices, sem novos candidatos. O journal já existente registra a decisão e o hash da ordenação; recusa mantém a ordem anterior. Não há alteração de autorização, efeitos ou schemas.

Ensaio integrado Linux e Windows HTTP D27 aprovado: CI 52641888118. No Linux, cinco missões de fixture, 19 traduções, recibos e reservas: proposta válida 3, inválida/instância divergente/ocupado/desligado 4 cada. Pausa e retomada da primeira no mesmo evento, sem reexecução. Windows testou somente o HTTP real, aceitação e recusas, não missão dinâmica. O servidor CAIN v0.6.12 é real; somente o modelo Ollama foi simulado. Memória e arquivos de fixture intactos.

456/456 testes locais aprovados (219 ÍMPETO, 105 EXEGESE, 132 Executor); 14 focais aprovados três vezes após correção.

Contenção observada em status do Gerente após admissão (SQLite bloqueado): somente a observação é repetida por até cerca de 2 s; a conexão da carteira espera até 2 s por bloqueio transitório. BEGIN IMMEDIATE, leases, quotas e reservas não mudaram; nenhum reenvio de sinal. Diagnóstico D23 registra estados e motivos na bancada sem tolerar falhas.

D23 Windows falhou inicialmente em signal_pause_resume (52641887984); diagnóstico acrescentado e nova rodada 52646845207 aprovada. Após correção final, Windows D22 (52646992355), D23 (52646992293) e D26 (52646992302) aprovados, com cinco repetições da revogação. D25 (52646845261) aprovado na rodada intermediária. A causa específica da falha D23 anterior permanece não isolada.

O CAIN recebe nomes relativos elegíveis, hash e critério tipado de linhas; não conteúdo, caminhos absolutos, credenciais ou texto do usuário. O ID de instância é correlação local, não autenticação. Timeout HTTP de inatividade de até 20 s, não garantia de prazo total; prazo e lease da missão são revalidados antes da materialização. A sugestão não demonstra criatividade generalizada. O perfil Windows D21 não oferece listagem dinâmica / dependências; não há fallback automático. O bootstrap no BIM instalado, o Ollama real e a homologação permanecem pendentes.

Código D27 integrado: ÍMPETO `a2a6095c1b2bda136a4e82ecc745ef0219469e14`, EXEGESE `0363a2aa0741ff863a2ef3d8fb3c1b16cb58b0de`, Executor `a3692370192fcf86b0f421dc446fa1cacf390dee`, CAIN `98346ff39b085ac3a330559a832c376478271951`. Correção de contenção/testes: ÍMPETO `d8bdbe09bc0b23b3daebd35f0d58e588f8993804`. [CI D27](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52641888118).

D28: fechar a lacuna de listagem dinâmica e dependências no adaptador Windows nativo, sem relaxar identidade da raiz, vínculos e recibos; depois validar bootstrap do BIM e modelo real.

## D28 — Contrato portátil para busca dinâmica

0.1.0-d28.candidate.1, 29/12/2026. A tradução D28 reaproveita os contratos tipados existentes: EXEGESE verifica catálogo, escopo, argumentos e dependência sem inferir capacidade a partir do sistema operacional. O perfil do Executor é uma escolha de configuração local, não uma instrução interpretada.

O perfil Windows dinâmico D28 é selecionado explicitamente em configuração local vinculada à missão e à identidade NTFS da raiz, com windows_candidate.profile = "dynamic-d28", approved = true e root_identity = [volume, índice]. O perfil D21 continua estático e não aceita missão dinâmica. Sem fallback automático e sem ampliação de efeitos: somente leitura, um critério de busca, files.list + capacidade correspondente (line_count, text_count ou sha256). O catálogo deriva da configuração local e não de instruções remotas.

CI Executor Windows D28 52648846054: três buscas reais NTFS (linhas, literal, SHA-256), seis recibos com consulta e replay preservados; recusas antes do predecessor e para nomes não listados. Symlink realmente criado e excluído, hardlinks excluídos, excesso de entradas e identidade divergente recusados. D21 estático aprovado, oito recibos, também no CI 52648845944. Arquivos de fixture intactos.

469/469 testes locais aprovados: 219 ÍMPETO, 105 EXEGESE, 145 Executor (13 novos D28).

CI Windows integrado D28 52648998169: cinco missões concluídas, 19 traduções, 19 recibos e 19 reservas. Proposta válida: 3 etapas, demais: 4. Pausa/retomada sem nova ativação; servidor HTTP CAIN real, Ollama simulado.

CI regressão D27 52648997897 aprovado no Linux e no transporte Windows. D21 Windows também aprovado em 52648845944. D28 não altera lógica do ÍMPETO ou EXEGESE; estende a bancada integrada e perfil do Executor.

A listagem não é um snapshot atômico e não fixa a identidade de cada arquivo entre tarefas: os nomes comprovados são reabertos e revalidados na execução. Prazo cooperativo entre chamadas síncronas; não é cancelamento de I/O de kernel. Somente raiz única em disco fixo NTFS, nomes simples ASCII e leitura até 1 MiB, sem recursão, sem escrita, sem shell ou acesso a outro SO. Ollama real, bootstrap BIM instalado, macOS e homologação continuam pendentes.

Executor código candidato `0fbe170d9f2fbb1caa74537f67f2eae8294d8ae4`; ÍMPETO bancada `74e793251ca602edef0d67dc782e6d7572f05ee7`; EXEGESE contrato inalterado `85a42119e7726d812fea6f715109df05084db920`; CAIN inalterado `98346ff39b085ac3a330559a832c376478271951`. [CI Executor D28](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52648846054); [CI tríade D28](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52648998169); [CI D27 regressão](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52648997897).

D29: validar provisionamento do host BIM e do CAIN com modelo Ollama real em ambiente local autorizado, mantendo as fronteiras da tríade e os perfis por capacidade. Não instalar nem ativar automaticamente.
