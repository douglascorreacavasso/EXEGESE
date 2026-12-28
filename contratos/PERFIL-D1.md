# Perfil operacional D1 — extensão sem alteração dos schemas 1.0.0

O contrato estrutural compartilhado permanece byte a byte igual ao D0. Este perfil descreve o subcampo semântico aceito pelo piloto local, não amplia autorizações.

| Critério de missão | Instrução PT-BR | Capacidade 1.0.0 | Inputs | Evidência |
|---|---|---|---|---|
| files.list.contains_any, min_count inteiro 1–50 | listar arquivos | files.list | path='.', max_entries=50 | entries: nomes ordenados de arquivos regulares da raiz; não recursivo |
| files.sha256.verified, path nome simples | calcular sha256 de NOME | files.sha256 | path=NOME | path, sha256 e bytes de arquivo regular (até 1 MiB) |

Semântica: read_only, scope.root.authorized (pré-condição, arguments vazio); pós-condição e verificador capability+'.receipt' (arguments iguais aos inputs). Prazo por comando até 30 s, checagens cooperativas. Nome de arquivo restrito a letras ASCII, números, ponto, hífen e sublinhado, começa com alfanumérico; nomes de caminho não são aceitos. Não seguir symlinks de arquivo ou hardlinks. A raiz autorizada é configuração local de laboratório confiável, não recebida de texto. O executor não executa shell, escrita de arquivos alvo, rede ou ação externa. Bancos de auditoria são separados, fora da raiz de teste. Para política diferente, usar banco dedicado.

ÍMPETO deriva tarefas independentes por critério em ordem, sem inferir autorização. Recibo válido: IDs/escopo e hash canônico do comando coincidem; fixture=false; verificação passada, evidência presente e digest igual; critério conferido. O status de sucesso não é suficiente sozinho. Respostas de falha não tornam critérios satisfeitos.

O exemplo D0 permanece didático e bloqueado; a execução efetiva usa apenas o novo perfil. No piloto, as chamadas são funções locais confiáveis, sem autenticação criptográfica de origem; o hash não é assinatura. Retomada requer chamada explícita; sem retry automático, lease distribuído, DAG ou integração externa. Idempotência é replay de observação previamente verificada, não prova de estado atual. Limites de tempo são cooperativos, sem garantia contra I/O travado; concorrência operacional não homologada.
