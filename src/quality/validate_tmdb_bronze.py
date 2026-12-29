import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

BRONZE_DIR = PROJECT_ROOT / "data" / "bronze" / "tmdb"

REQUIRED_COLUMNS = [
    "id",
    "content_type",
    "source",
    "ingestion_run_id",
    "source_file"
]

def validate_catalog(file_path):

    print("\n" + "-" * 60)
    print(f"validando o arquivo: {file_path}")
    print("-" * 60)

    df = pd.read_parquet(file_path)

    checks ={}

    checks["Possui registros"] = not df.empty

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    checks["Colunas obrigatorias presentes: "] = len(missing_columns) == 0

    if missing_columns:
        print(f"Colunas ausentes: {missing_columns}")

    if "id" in df.columns:

        checks["IDs não nulos: "] = df["id"].notna().all()
        checks["IDs unicos: "] = not df["id"].duplicated().any()

    if "content_type" in df.columns:

        expected_type  = file_path.parent.parent.name

        checks["Tipo de conteudo conssistentes"] = (
            df["content_type"].eq(expected_type).all()
        )

    metadata_colunms = [
        "source",
        "ingestion_run_id",
        "source_file"
    ]

    if all(col in df.columns for col in metadata_colunms):

        checks["Metadados de rastreabilidade válidos: "] = (
            df[metadata_colunms].notna().all().all()
        )

    print("\nResultado das verificações: ")

    for check_name, result in checks.items():

        status = "APROAVDO" if result else "REPROVADO"
        print(f"{check_name}: {status}")

    approved = all(checks.values())

    print("\n Resultado final: ")

    if approved:
        print("CATALOGO APROVADO")
    else:
        print("CATALOGO REPROVADO")

    return {
        "file": str(file_path),
        "records": len(df),
        "checks": checks,
        "approved": approved
    }

def validate_all_catalogs():
    print("\nIniciando validação da camada BRONZE TMDB")

    parquet_files = sorted(BRONZE_DIR.rglob("*.parquet"))

    print(f"Catálogos encontrados:  {len(parquet_files)}")

    if  not parquet_files:
        print("Nenhum catalogo Parquet encontrado.")
        return

    results  = []

    for file_path in parquet_files:
        try:
            result = validate_catalog(file_path)

            results.append(result)

        except Exception as error:
            print(f"Erro ao validar {file_path}: {error}")

            results.append({
                "file": str(file_path),
                "records": 0,
                "checks": {},
                "approved": False
            })

    approved_catalogs = sum(
        result["approved"] for result in results
    )

    reject_catalogs = len(results) - approved_catalogs

    total_records = sum(
        result["records"] for result in results
    )

    print("\n" + "-" *  60)
    print("RELATÓRIO GERAL DE QUALIDADE - BRONZE TMDB")
    print("-" * 60)

    print(f"Catálogos encontrados: {len(parquet_files)}")
    print(f"Catálogos aprovados: {approved_catalogs}")
    print(f"Catálogos reprovados: {reject_catalogs}")
    print(f"Total de registros analisados: {total_records}")

    approval_rate =(approved_catalogs / len(results)) * 100

    print(f"Taxa de aprovação: {approval_rate:.2f}%")

    print("\nVALIDAÇÃO CONCLUÍDA")

if __name__ == "__main__":
    validate_all_catalogs()