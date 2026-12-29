import os
from pathlib import Path

import requests
from dotenv import load_dotenv

#localiza a raiz do projeto
PROJECT_ROOT = Path(__file__).resolve().parents[2]

#carrega as variaveis do arquivo .env
load_dotenv(PROJECT_ROOT / ".env")

#recupera o token sem exibi-lo
TMDB_TOKEN = os.getenv("TMDB_TOKEN")

#endpoint de configuração do TMDB
URL =  "https://api.themoviedb.org/3/configuration"

def test_connection():
    if not TMDB_TOKEN:
        print("Erro: TMDB_TOKEN não encontardo no arquivo .env")
        return

    headers = {
        "Authorization": f"Bearer {TMDB_TOKEN}",
        "accept": "application/json"
    }

    try:
        response = requests.get(
            URL,
            headers = headers,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        print("Conexão com TMDB estabelecida.")
        print(f"Base URL das imagens: {data['images']['base_url']}")
        print(f"URL segura: {data['images']['secure_base_url']}")

    except requests.exceptions.HTTPError as error:
        print(f"Erro HTTP: {error}")
        print(f"Resposta da API: {response.text[:500]}")

    except requests.exceptions.RequestException as  error:
        print(f"Erro na requisição: {error}")

    except ValueError:
        print("Erro: a resposta não contém json válido.")

if __name__ == "__main__":
    test_connection()