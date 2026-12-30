# Perfil D21 — candidato Windows opt-in

Candidato `0.1.0-d21.candidate.1`; mesmos quatro schemas, proof.py e goal_logic.py.

O candidato exige Windows nativo, configuração local aprovada, raiz absoluta em disco fixo NTFS, identidade de volume/arquivo explícita, missão estática e somente leitura. Seis capacidades existentes (SHA-256, tamanho, ocorrências, linhas, palavras e estatísticas); oito critérios. Não inclui listagem, busca dinâmica, escrita, shell, rede ou aprendizado operacional Windows. O perfil padrão POSIX e seus vínculos históricos permanecem.

Configuração RPC local exclusiva: `mission`, `db`, `root`, `windows_candidate` com `approved: true` e `root_identity: [volume_serial, file_index]` de origem confiável. O envelope RPC não pode definir este perfil. Use banco exclusivo. Não obter a identidade a partir de conteúdo do comando ou adotar automaticamente raiz desconhecida.

ÍMPETO conserva despacho sem prova; EXEGESE respeita catálogo. Vínculo candidato inclui identidade, criação, caminho e perfil; nenhum fallback. O método padrão platform_profile() não anuncia Windows automaticamente.

Sem homologação nativa, nenhuma alegação de segurança absoluta, proteção contra adulteração arbitrária de SQLite ou prazo rígido durante chamadas síncronas. O banco candidato não aceita o vínculo POSIX. Telas D14 continuam maquetes; BIM/CAIN/Gerente e macOS não homologados. Sem merge, instalação, migração ou novo efeito.
