import os
import requests
from dotenv import load_dotenv

import json
from datetime import datetime
from pathlib import Path
import logging
import colorlog

load_dotenv()

TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_TOKEN = os.getenv("TMDB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {TMDB_TOKEN}",
    "accept": "application/json"
}

REQUEST_TIMEOUT = 30
MAX_PAGES = 5

LOG_DIR = Path(__file__).resolve().parents[2] / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

console_handler = colorlog.StreamHandler()

console_handler.setFormatter(
    colorlog.ColoredFormatter(
        "%(asctime)s | %(log_color)s%(levelname)s%(reset)s | %(message)s",
        log_colors={
            "DEBUG": "white",
            "INFO": "cyan",
            "WARNING": "yellow",
            "ERROR": "red",
            "CRITICAL": "bold_red",
        }
    )
)

file_handler = logging.FileHandler(
    LOG_DIR / "tmdb_ingestion.log",
    encoding="utf-8"
)

file_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
)

logging.basicConfig(
    level=logging.INFO,
    handlers=[
        console_handler,
        file_handler
    ]
)

logger = logging.getLogger(__name__)

if not TMDB_TOKEN:
    raise RuntimeError("TMDB_TOKEN não encontrado no arquivo .env")

print("Configuração TMDB carregada com sucesso.")

def fetch_tmdb_page(endpoint, page):
    url = f"{TMDB_BASE_URL}/{endpoint}"

    params = {
        "page": page,
        "language": "en-US"
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    return response.json()

def save_raw_response(endpoint, page, data, run_id):
    content_type = endpoint.split("/")[1]

    output_dir  = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "raw"
        / "tmdb"
        / content_type
        / "discover"
        / run_id
    )

    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / f"page_{page:04d}.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data,file, ensure_ascii=False, indent=4)

    return file_path

def ingest_catalog(endpoint, run_id):
    logger.info("Iniciando ingestão: %s", endpoint)

    pages_processed = 0
    total_records = 0
    status = "success"
    error_message = None

    for page in range(1, MAX_PAGES + 1):
        try:
            data =  fetch_tmdb_page(endpoint, page)

            file_path = save_raw_response(
                endpoint=endpoint,
                page=page,
                data=data,
                run_id=run_id
            )

            records = len(data["results"])

            pages_processed += 1
            total_records += records

            logger.info(
                "Endpoint: %s | Página: %s de %s | Registros: %s | Arquivo: %s",
                endpoint,
                page,
                MAX_PAGES,
                records,
                file_path.name
            )

        except  requests.exceptions.RequestException as error:
            logger.exception("Falha na gestão de endpoints %s na página %s", endpoint, page)
            break

    logger.info(
        "Ingestão finalizada: %s | Status: %s",
        endpoint,
        status
    )

    return {
        "endpoint": endpoint,
        "pages_processed": pages_processed,
        "total_records": total_records,
        "status": status,
        "error_message": error_message
    }


def save_ingestion_manifest(run_id, execution_summary):
    manifest_dir = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "raw"
        / "tmdb"
        / "_manifests"
    )

    manifest_dir.mkdir(parents=True, exist_ok=True)

    manifest_path = manifest_dir / f"run_{run_id}.json"

    manifest = {
        "source": "TMDB API",
        "run_id": run_id,
        "execution_timestamp": datetime.now().isoformat(),
        "max_pages_per_endpoint": MAX_PAGES,
        "endpoints": execution_summary
    }

    with open(manifest_path, "w", encoding="utf-8") as file:
        json.dump(manifest, file, ensure_ascii=False, indent=4)

    return manifest_path

if __name__ == "__main__":
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    endpoints = [
        "discover/movie",
        "discover/tv"
    ]

    execution_summary = []

    for endpoint in endpoints:
        result = ingest_catalog(
                        endpoint=endpoint,
                        run_id=run_id
        )

        execution_summary.append(result)

    manifest_path = save_ingestion_manifest(
        run_id=run_id,
        execution_summary=execution_summary
    )

    print("\nResumo daexecução:")

    for result in execution_summary:
        print(
            f"{result['endpoint']} | "
            f"Páginas: {result['pages_processed']} | "
            f"Registros: {result['total_records']} | "
            f"Status: {result['status']}"
        )

    print(f"\nManifesto salvo em: {manifest_path}")