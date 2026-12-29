# Perfil D15 — coerência de decisão e evidência

Candidato `0.1.0-d15.candidate.1`. Baseline operacional D13 e arquitetura D14. Contratos mission/command/result/wire 1.0.0 mantidos byte a byte (MANIFEST-D15.json); catálogo, APIs e bancos sem alteração de estrutura.

## Invariante compartilhada
O mesmo código puro `proof.py` é copiado nos três receptores; cada processo usa seu próprio schema e banco, sem dependência cruzada. Validar identidade da missão/tarefa/comando/escopo, status/efeito/verificação, hash de evidência, forma e coerência semântica com inputs quando disponíveis. Hash consistente não autentica fonte nem comprova realidade física.

- ÍMPETO: distingue operação verificada de critério atingido; preserva evidência negativa válida, classifica retorno desconhecido como uncertain e não declara esgotamento se candidatos selecionados não foram observados.
- EXEGESE: ensino explícito exige observação compatível com comando recompilado; entradas de dependências têm tipo correto; catálogo copiado único.
- Executor: revalida replay/lookup, predecessores e observações novas; nenhum despacho para reparar prova divergente; sem ampliar autorização. Predecessor antigo sem comando original tem verificação parcial documentada.

Nenhuma migração de bancos, revisão retroativa de estados antigos, modelo neural, nova capacidade, nova tela, homologação ou instalação. D14 continua como referência de maquetes e arquitetura-alvo.
