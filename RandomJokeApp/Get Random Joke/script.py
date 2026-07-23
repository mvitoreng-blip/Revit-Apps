# -*- coding: utf-8 -*-
"""
PyRevit Script - Random Joke Generator
Descrição: Obtém uma piada aleatória de uma API externa e exibe no console

APIs suportadas:
1. JokeAPI (https://jokeapi.dev) - Piadas em inglês
2. Official Joke API (https://official-joke-api.appspot.com) - Piadas em inglês

Author: mvitoreng-blip
"""

import json
import sys

try:
    # Tentar usar urllib (Python 2 e 3)
    try:
        import urllib2 as urllib_request
    except ImportError:
        import urllib.request as urllib_request
    
    print("="*70)
    print("RANDOM JOKE GENERATOR")
    print("="*70)
    print("\nBuscando uma piada aleatória...")
    
    # URL da API de piadas
    api_url = "https://official-joke-api.appspot.com/random_joke"
    
    try:
        # Fazer requisição à API
        response = urllib_request.urlopen(api_url)
        data = json.loads(response.read().decode('utf-8'))
        
        print("\n" + "-"*70)
        print("PIADA #{} - Categoria: {}".format(data.get('id'), data.get('type')))
        print("-"*70)
        print("\n📖 " + data.get('setup', 'N/A'))
        print("\n😂 " + data.get('punchline', 'N/A'))
        print("\n" + "="*70)
        
    except Exception as e:
        print("\nErro ao conectar à API: {}".format(str(e)))
        print("Tentando API alternativa...")
        
        # Tentar API alternativa
        api_url_alt = "https://jokeapi.dev/random?type=single"
        try:
            response = urllib_request.urlopen(api_url_alt)
            data = json.loads(response.read().decode('utf-8'))
            
            print("\n" + "-"*70)
            print("PIADA - Categoria: {}".format(data.get('category', 'General')))
            print("-"*70)
            print("\n😂 " + data.get('joke', 'N/A'))
            print("\n" + "="*70)
            
        except Exception as e2:
            print("Erro ao conectar à API alternativa: {}".format(str(e2)))
            print("\nDica: Verifique sua conexão com a internet")

except ImportError as e:
    print("Erro: Módulo não disponível - {}".format(str(e)))
    print("Certifique-se de que o PyRevit está corretamente instalado")
