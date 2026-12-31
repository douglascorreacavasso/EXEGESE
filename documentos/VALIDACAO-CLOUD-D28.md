# D28 — gate portátil EXEGESE

Em 31/12/2026, na base db22548cb1d124191d5e4c174feed0df36417a8b, executaram-se 105/105 testes de interpretação em Python 3.12 Linux; verificação de 3 schemas, 3 fixtures, 7 negativos, 3 hashes e correlação de IDs também passou. A nova CI independente no PR repete essas verificações.

As quatro definições D28 e os dois módulos compartilhados (`proof.py`, `goal_logic.py`) foram confrontados byte a byte no mesmo checkout dos três candidatos. Não se alterou a gramática, o catálogo permitido, o escopo nem o mecanismo de autorização. Nenhuma promoção ou instalação. O gate de integração cruzada será mantido no ÍMPETO; homologação do host real e GUI local não se confunde com teste portátil.
