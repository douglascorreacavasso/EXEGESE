# Perfil D6 — replanejamento em ondas, sequência e leitura de linhas

Schemas D0 1.0.0 e wire D4 preservados; operações D6 usam as estruturas existentes.

## ÍMPETO
- Meta exclusiva `files.locate_lines` com argumentos `min_lines` (1..1048576), `max_candidates` (1..49) e `wave_size` (1..max_candidates). Exige files.list e files.line_count e orçamento >= 1+max_candidates. Critério direto `files.line_count.at_least` com path e min_lines também é aceito.
- O recibo do seed autoriza apenas nomes de arquivos candidatos da raiz; o pool de nomes ordenado, cursor e criação de tarefas/journal são persistidos de forma transacional sob lease. A primeira onda materializa até wave_size nomes; só após todas as tarefas materializadas serem terminais sem alvo, próxima onda é ativada, sem repetir IDs. Achado comprovado dispensa pendentes; esgotamento é closed_incomplete. Cancelamento/prazo impedem expansão. Não há replanejamento aberto, recursão ou geração de objetivos novos.
- A experiência D5 continua particionada, digest da meta de linhas inclui predicado e mínimo (não tamanho da onda); somente recibos verificados geram aprendizado. Não transfere autorização.
- CainProvider opt-in local: porta e instance id configurados explicitamente, modelo informado pelo operador, GET /api/health e POST /api/chat em 127.0.0.1, sem redirecionar, sem shell. Envia apenas hash de objetivo, índices, nomes elegíveis e texto de solicitação; não envia conteúdo/escopo/autorização. Resposta deve ser lista JSON de todos os índices sem duplicação. Validação D4 e fallback de ExperienceBook preservados; experiência já existente tem prioridade. A identidade declarada é correlação, não autenticação criptográfica. Configuração desativada por padrão, socket timeout e limite de resposta. A API CAIN v0.6.12 consultada no [server.py](https://github.com/douglascorreacavasso/CAIN/blob/main/server.py) não é API formal de planejamento; teste usa double HTTP local, sem rodar CAIN/Ollama real.

## EXEGESE
- Gramática de `contar linhas de NOME`, catálogo files.line_count v1.0.0 read_only.
- `preview(mission, task_ids, instruction)`: 2..8 cláusulas por ponto e vírgula fora de aspas, IDs únicos explícitos, limite total da missão. Cada cláusula passa pela gramática/catálogo normalmente, cadeia de dependências por IDs; se qualquer cláusula falhar, nenhuma sequência retornada. Não consulta aliases, não persiste, não modifica DAG, não executa. Sem inferência de subtarefas abertas.
- Worker permite operação translate existente com {mode:"sequence",task_ids,instruction}; resposta {commands:[...]}. Cliente LocalWorker.preview_sequence valida correlação, escopo, IDs e dependências. A prévia não autoriza execução e não é usada automaticamente no DAG D6, que permanece derivado de critérios autorizados.

## Executor
- Quinta capacidade read-only files.line_count com inputs {path}, evidência {path,lines,bytes,sha256}. UTF-8 estrito sem NUL; conta quebras LF e última linha não vazia sem LF (CRLF conta como uma quebra, CR isolado não é separador). Arquivo vazio 0; teto 1 MiB, sem links/hardlinks ou caminhos externos. Duas observações compatíveis, mesmo binding, recibos e idempotência.
- Política da meta files.locate_lines checa independentemente min_lines, wave_size, orçamento, seed, ID, dependência e pertinência do nome ao recibo de listagem. Cursor de ondas é responsabilidade do ÍMPETO, não uma autorização de acesso mais ampla. Telemetria D5 preservada. Adaptador Linux POSIX 1.4.0, não Windows homologado.

## Limites e provas
140 testes funcionais locais (17 novos) e regressões de formato D0 aprovadas. Nenhuma escrita nos alvos, shell arbitrário, integração BIM real, execução no PC físico, CAIN com Ollama real ou Windows homologado. Documentos Word incluem desenhos e fluxo; fontes DOT e Mermaid permanecem versionadas. Não promover candidato sem homologação.
