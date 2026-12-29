# TMDB — Data Source Specification

## 1. Source Overview

- **Source:** The Movie Database (TMDB)
- **Source type:** REST API
- **API version:** v3
- **Format:** JSON
- **Authentication:** Bearer Token
- **Base URL:** `https://api.themoviedb.org/3`
- **Purpose:** Provide real movie and television metadata for the Netflix Analytics project.

## 2. Business Purpose

The TMDB API will be used as the primary source of catalog metadata.

The collected data will support:
- Catalog exploration and analytics
- Movie and TV show classification
- Genre analysis
- Metadata enrichment
- Integration with external rating datasets
- Analytical data modeling

## 3. Initial Endpoints

| Endpoint | Entity | Purpose |
|---|---|---|
| `/discover/movie` | Movies | Catalog ingestion |
| `/discover/tv` | TV Shows | Catalog ingestion |
| `/genre/movie/list` | Movie Genres | Genre dimension |
| `/genre/tv/list` | TV Genres | Genre dimension |
| `/movie/{id}` | Movie Details | Metadata enrichment |
| `/tv/{id}` | TV Details | Metadata enrichment |

## 4. Ingestion Strategy

The initial ingestion will use paginated requests.

The pipeline will:
1. Request catalog records from the API.
2. Iterate through available pages.
3. Store original JSON responses in the raw layer.
4. Extract source identifiers.
5. Retrieve details for selected catalog records.
6. Track ingestion timestamps and source metadata.
7. Support repeatable execution and future incremental updates.

## 5. Data Storage

- Raw: Original API responses in JSON format.
- Bronze: Persisted source records with ingestion metadata.
- Silver: Standardized and validated catalog entities.
- Gold: Analytical models and business-ready datasets.

## 6. Reliability Requirements

The ingestion process must support:
- HTTP error handling
- API rate-limit handling
- Request timeouts
- Retry policies
- Logging
- Duplicate prevention
- Reproducible execution

## 7. Limitations

TMDB metadata does not represent Netflix's internal catalog or member behavior.

Catalog coverage depends on the endpoints, filters and pagination strategy used.

The API does not provide Netflix viewing events or recommendation interactions.

## 8. Attribution

This product uses the TMDB API but is not endorsed or certified by TMDB.

Source: https://www.themoviedb.org/

Documentation: https://developer.themoviedb.org/docs/getting-started

## 9. Initial Ingestion Parameters

### Movies
- Endpoint: /discover/movie
- Language: en-US
- Sort: popularity.desc
- Include Adult: false
- Initial Test Pages: 5

### TV Shows
- Endpoint: /discover/tv
- Language: en-US
- Sort: popularity.desc
- Initial Test Pages: 5

### Pagination
- Start at page 1
- Read total_pages from API response
- Respect maximum page 500
- Do not assume fixed page size

### Deduplication
- Source identifier: TMDB ID
- Preserve original API response
- Track ingestion timestamp

### Error Handling
- HTTP 429: respect rate limiting and retry cautiously
- HTTP 5xx: retry transient errors
- HTTP 401/403: stop and investigate authentication or permissions
- Timeout: log failure and retry with bounded attempts