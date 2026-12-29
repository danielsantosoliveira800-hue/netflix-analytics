import json
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_ROOT / "data" / "raw" / "tmdb"
BRONZE_DIR = PROJECT_ROOT / 'data' / 'bronze' / 'tmdb'

def  transform_raw_to_bronze():

    print("Iniciando transformação Raw → Bronze...")

    json_files = list(RAW_DIR.rglob("page_*.json"))

    if not json_files:
        print("Nenhum arquivo JSON encontrado.")
        return

    grouped_files = {}

    for file_path in json_files:

        content_type = file_path.parents[2].name
        ingestion_run_id = file_path.parent.name

        key = (content_type, ingestion_run_id)

        grouped_files.setdefault(key,[]).append(file_path)

    for (content_type, ingestion_run_id), files in grouped_files.items():

        records  = []

        for file_path in files:

            with open(file_path, "r", encoding="utf8") as file:
                data = json.load(file)

            results = data.get("results", [])

            for record in results:

                record["content_type"] = content_type
                record["source"] = "TMDB"
                record["ingestion_run_id"] = ingestion_run_id
                record["source_file"] = file_path.name

                records.append(record)

        df = pd.DataFrame(records)

        output_dir = (
            BRONZE_DIR
            / content_type
            / ingestion_run_id
        )

        output_dir.mkdir(parents=True, exist_ok=True)

        output_file = output_dir  / "catalog.parquet"

        df.to_parquet(output_file, index=False)

        print(
            f"\nBronze gerada com sucesso!\n"
            f"Tipo de conteúdo: {content_type}\n"
            f"Execução: {ingestion_run_id}\n"
            f"Arquivos processados: {len(files)}\n"
            f"Registros processados: {len(df)}\n"
            f"Colunas geradas: {len(df.columns)}\n"
            f"Arquivo salvo em: {output_file}\n"
        )

if __name__ == "__main__":
    transform_raw_to_bronze()