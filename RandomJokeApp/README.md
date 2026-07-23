# Random Joke Generator App

## Descrição
App PyRevit que gera piadas aleatórias usando APIs externas. Uma forma divertida de se descontrair enquanto trabalha no Revit! 😄

## Funcionalidades
- ✅ Busca piadas aleatórias de APIs externas
- ✅ Suporte a múltiplas APIs (fallback automático)
- ✅ Formatação elegante no console
- ✅ Tratamento de erros e conexão
- ✅ Sem dependências adicionais

## APIs Suportadas
1. **Official Joke API** - `https://official-joke-api.appspot.com`
   - Piadas Setup/Punchline
   - Categorias diversas

2. **JokeAPI** - `https://jokeapi.dev`
   - Piadas em single format
   - Múltiplas categorias

## Instalação

1. Clone ou baixe este repositório
2. Copie a pasta `RandomJokeApp` para:
   ```
   C:\Users\[SeuUsuário]\AppData\Roaming\pyRevit\Extensions\
   ```
3. Reinicie o Revit
4. O botão aparecerá na aba PyRevit

## Como Usar

1. Clique no botão **"Get Random Joke"** na aba PyRevit
2. Uma piada aleatória será exibida no console
3. Aproveite! 😂

## Estrutura de Pastas

```
RandomJokeApp/
├── bundle.yaml
├── __init__.py
├── README.md
└── Get Random Joke/
    ├── __init__.py
    └── script.py
```

## Requisitos
- Revit 2020+
- PyRevit instalado e configurado
- Conexão com a internet

## Exemplo de Saída

```
======================================================================
RANDOM JOKE GENERATOR
======================================================================

Buscando uma piada aleatória...

----------------------------------------------------------------------
PIADA #1 - Categoria: General
----------------------------------------------------------------------

📖 Why don't scientists trust atoms?

😂 Because they make up everything!

======================================================================
```

## Autor
mvitoreng-blip

## Versão
1.0.0

## Licença
MIT