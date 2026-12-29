# EXEGESE — telas operacionais D24

Suplemento das maquetes D14, usando Tkinter/ttk, cores existentes e três abas. Diagrama de navegação implementada (não captura).

![Mapa das telas](diagramas/D24-telas.png)

| Área | Dados | Ações ligadas |
|---|---|---|
| Mesa de interpretação | ID de tarefa, instrução, contrato proposto | Validar prévia; copiar contrato |
| Comandos e referências | Catálogo filtrado, diagnóstico e comandos do objetivo | Consultar catálogo e diagnóstico |
| Histórico | Traduções persistidas da missão, detalhe do comando | Atualizar; selecionar registro |

## Abrir

Com Python, dependências de testes e Tk instalados, PYTHONPATH apontado para programa, fornecer configuração/journal já preparado pelo host:

```powershell
python -m exegese.desktop --config CAMINHO_CONFIG_EXEGESE_JSON
```

A gramática de prévia não aplica aliases aprendidos; aprendizado, resolução explícita de referências, ajustes semânticos e emissão persistida permanecem no fluxo D23. Catálogo declarado não comprova disponibilidade online.

As áreas D14 que não aparecem como ações ligadas continuam planejamento. A aprovação do candidato não é instalação nem homologação do layout ou acessibilidade.
