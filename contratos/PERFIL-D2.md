# Perfil D2 — DAG, catálogo e reconciliação local (contrato 1.0.0)

Extensão sem alteração dos três JSON Schemas nem do manifesto D0. O D1 continua reproduzível. Escopo e política local permanecem independentes do texto. As três bases SQLite permanecem separadas.

## Capacidades do adaptador

| Capacidade 1.0.0 | Instrução fechada | Entradas | Evidência |
|---|---|---|---|
| files.list | listar arquivos; listar até N arquivos (1–50) | path='.', max_entries inteiro 1–50 | entries ordenadas de arquivos regulares |
| files.sha256 | calcular sha256 de NOME | path=NOME | path, bytes, sha256 |
| files.stat | verificar tamanho de NOME | path=NOME | path, bytes |

files.stat.size_is: critério com path=NOME, bytes inteiro 0–1 MiB; ÍMPETO confere igualdade real. Mantidos os limites e recusas do D1, mesmo escopo, verificador capability+'.receipt' e pós-condição com os inputs. Catálogo local retorna mapa {capacidade: {version:'1.0.0', effect:'read_only'}} apenas quando autorizada pela missão e implementada no ambiente. EXEGESE pode receber mapa do Executor; interseção estrita sem ampliar permissão. Nenhum shell, escrita nos alvos, rede, credenciais ou ações externas.

## DAG/controle local (não muda o schema de missão)

ÍMPETO gera tarefas a partir dos critérios. Opções locais confiáveis opcionais: dependencies={task_id: [task_id, ...]}, prioridades priorities={task_id: inteiro -100..100}. IDs task-NNN seguem posição de critério; até 32 dependências por tarefa, recusados ciclos, próprios, desconhecidos e repetidos. Ordem: reconciliação de despacho pendente primeiro, depois prioridade decrescente e ID estável. Só despacha se todos os critérios predecessores estiverem comprovados. Executor independentemente exige recibos de ação bem-sucedida dos predecessores; ele não valida os critérios de negócio de ÍMPETO. Sidecar torna-se imutável após registro; retomada utiliza a versão salva.

Estados: pending, dispatching, succeeded, failed, blocked, uncertain, cancelled. Journal persiste comando e tentativa antes de chamar o Executor. Conexão/timeout/SQLite operacional sem recibo permite lookup pela identidade/hash, ou replay da mesma chave se ainda houver orçamento. Uma falha comprovada não é reexecutada automaticamente. Esgotamento sem comprovação vira uncertain, nunca sucesso. Recibo persistido é histórico, não uma observação nova do estado atual. stop cooperativo entre operações: cancel(key), pausa por max_steps, retomada explícita resume=True. O cancelamento de uma missão já pausada é materializado no próximo run/resume; não interrompe chamada em curso.

Lease SQLite local com token e validade de 60 segundos, renovação nas fronteiras transacionais; apenas titular vigente grava estado. Se perder lease, a confirmação antiga não grava. O Executor serializa SQLite e reutiliza recibos pela chave. Não é fencing distribuído nem autorização para efeitos mutáveis; um processo estagnado pode continuar I/O de leitura. Relógio de parede e checagens cooperativas, sem garantia de interrupção de I/O travado. Concorrência operacional reduzida a um loop. Orçamento de duração verificado entre despachos e no aceite; teto de tentativa por tarefa, sem garantia de deadline rígido. Retomada D1: registros antigos ganham journal e opções padrão; não se infere número de tentativas anteriores.

## Fronteiras futuras (planejamento)

BIM/Gerente fornece missão, autorização explícita, orçamento e catálogo de recursos; ÍMPETO gerencia critérios e estado. CAIN/MÉTIS pode propor alternativas ou caminhos, mas proposta é dado, nunca um comando autorizado; nova tarefa depende de cobertura pelo objetivo, política independente, orçamento e catálogo. Não existe chamada real CAIN/BIM nesta versão. Nenhum modelo LLM obrigatório: interpretação fechada e determinística. Adaptador Windows exige validação real de reparse points, permissões e isolamento; não declarar suporte somente por simulação.
