# Verificação D21 — EXEGESE

29/12/2026. Candidato 0.1.0-d21.candidate.1.

**101/101 testes (99 anteriores + 2 novos).** 412 testes locais: 397 regressões da D20 e 15 novos casos. Três verificações D0 de formato. Os testes do novo perfil usam doubles da API ou a recusa real em Linux; não comprovam a execução Win32.

Novos casos: `testes/test_interpretador_d21.py`.

## Reprodução

```bash
for d in EXEGESE EXECUTOR-UNIVERSAL IMPETO; do
  (cd "$d" && PYTHONPATH="programa:../EXEGESE/programa:../EXECUTOR-UNIVERSAL/programa" python -m unittest discover -s testes -p 'test_*.py' && python testes/test_contratos.py) || exit 1
done
```

No Windows nativo, clone o candidato, instale os requisitos de testes e execute em PowerShell:

```powershell
python -m pip install -r testes/requirements.txt
python exemplos/windows_d12_lab.py --allow-native
python exemplos/windows_d21_lab.py --allow-native
```

Ensaio exemplos/windows_d21_lab.py --allow-native: bancada de fixtures temporárias com RPC real, oito critérios previstos, dependência, rejeição de caminho não concedido, hardlink, raiz divergente e replay/lookup. Executado neste host: exit 2, executed=false, homologated=false. Sondas D9/D10 continuam separadas.

Sem homologação nativa, nenhuma alegação de segurança absoluta, proteção contra adulteração arbitrária de SQLite ou prazo rígido durante chamadas síncronas. O banco candidato não aceita o vínculo POSIX. Telas D14 continuam maquetes; BIM/CAIN/Gerente e macOS não homologados. Sem merge, instalação, migração ou novo efeito.


## Evidência nativa — 29/12/2026

- [CI 52571641639](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52571641639): falha por divergência do caminho final da raiz temporária. Resolução do caminho físico da fixture antes da concessão explícita; regra do adaptador mantida.
- [CI 52571930105](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52571930105): falha na limpeza da fixture devido a conexão SQLite aberta. Fechamento explícito antes de remover a pasta.
- [CI 52572130049](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52572130049): **sucesso** em Windows real (runner GitHub, Python 3.12), commit `a85e14c82a462f5e814e0ca5f634722b221cd4f3`: executed=true, criteria=8, capabilities=6, receipts=8, hardlink_refused=true, replay_unchanged=true, root_mismatch_denied=true, homologated=false.

As duas correções limitaram-se ao script de bancada. A regressão local do Executor após os ajustes confirmou 128/128. A tríade completa ainda não foi executada nativamente no Windows; Windows de produção, GUI e BIM/CAIN/Gerente continuam não homologados. O próximo gate é a integração dos três componentes no Windows autorizado, sem novas capacidades.
