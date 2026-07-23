# Conduit Length Transfer App

## Descrição
App PyRevit para Revit 2024 que copia o valor do parâmetro **"Conduit Length"** para o parâmetro **"Total Conduits Length"** em Conduit Fittings selecionados.

## Funcionalidades
- ✅ Transferência automática de valores entre parâmetros
- ✅ Processamento de múltiplos elementos selecionados
- ✅ Tratamento de erros e relatório detalhado
- ✅ Suporte a desfazer (Ctrl+Z)

## Instalação

1. Clone ou baixe este repositório
2. Copie a pasta `ConduitLengthApp` para:
   ```
   C:\Users\[SeuUsuário]\AppData\Roaming\pyRevit\Extensions\
   ```
3. Reinicie o Revit
4. O botão aparecerá na aba PyRevit

## Como Usar

1. No Revit 2024, selecione os Conduit Fittings desejados
2. Clique no botão **"Transfer Conduit Length"** na aba PyRevit
3. Verifique o console para o relatório de operação

## Estrutura de Pastas

```
ConduitLengthApp/
├── bundle.yaml
├── __init__.py
├── README.md
└── Transfer Conduit Length/
    ├── __init__.py
    └── script.py
```

## Requisitos
- Revit 2024
- PyRevit instalado e configurado
- Elementos com os parâmetros "Conduit Length" e "Total Conduits Length"

## Autor
mvitoreng-blip

## Versão
1.0.0
