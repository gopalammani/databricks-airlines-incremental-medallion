# databricks-airlines-incremental-medallion
End-to-end Databricks Data Engineering project implementing incremental ingestion of ASA Airlines flight data (1987–2008) using Medallion Architecture, PySpark, Delta Lake, parameterized pipelines, and AI/BI dashboards.

## Project overview

This repository is a development scaffold for incrementally onboarding the ASA Airlines flight dataset for 1987–2008 into a Databricks Bronze → Silver → Gold architecture. The checked-in files document the intended design and provide implementation placeholders; they do not yet implement production ingestion or transformations.

## Business requirements

- Onboard flight data by an explicitly selected year and retain historical data.
- Make reruns safe and prevent duplicate or accidental destructive processing.
- Protect the existing 2001 and 2002 data: never overwrite or delete it.
- Keep the processing status and decision for 2003 unresolved until the data owner confirms whether it has already been processed.
- Provide traceable data-quality and reconciliation checks, plus analytics-ready aggregates for dashboards.

## Technical architecture

The source is read as a year-specific CSV and is intended to pass through three Delta Lake layers. Bronze retains source-oriented records and ingestion metadata; Silver applies agreed schema, typing, and quality rules; Gold holds business-approved aggregates. The exact catalog, schemas, table names, source schema, and Gold grain/keys are deliberately not specified here and must be confirmed before implementation.

## Technology stack

- Azure Databricks and Apache Spark / PySpark
- Delta Lake for managed transactional storage and incremental updates
- Databricks Jobs or Workflows for parameterized orchestration
- SQL for validation and dashboard queries
- Python and JSON for reusable code and environment configuration
- GitHub for version control and review

## Source dataset

The ASA Airlines CSV files are expected at `dbfs:/databricks-datasets/asa/airlines/{year}.csv`, with years spanning 1987–2008. Confirm the available files, header/schema, encoding, and source data characteristics in the target workspace before building readers or transformations.

## Medallion layers

- **Bronze:** Append source records for an explicitly selected year, preserving source values and adding traceable ingestion metadata. Define the duplicate/replay behavior before implementing writes.
- **Silver:** Apply an agreed schema, type conversions, standardization, and documented data-quality rules while retaining lineage to Bronze.
- **Gold:** Publish business-approved aggregates for dashboard use. Define the aggregation grain, merge key, and late-arriving/correction policy before implementing a Delta `MERGE`.

## Incremental loading and idempotency

Pass the target year as a job parameter; do not infer a production year range from this scaffold. Process only years approved by the data owner. Design writes to be retry-safe using a confirmed source identity and target key, and ensure the same year can be rerun without unintended duplicates or data loss. Preserve historical records and do not implement historical reload, overwrite, or delete behavior without explicit approval. The ambiguity over 2003 is an unresolved configuration decision; do not process it until resolved. See [docs/incremental_loading.md](docs/incremental_loading.md).

## Data quality checks

Planned checks include source/target row-count reconciliation, required-field and type checks once the schema is confirmed, duplicate detection at an approved grain, year-range validation, and Silver-to-Gold reconciliation. Validation must report failures explicitly and must not silently convert errors into successful runs. The scripts under `validation/` are placeholders.

## Dashboard requirements

Provide business-approved views of flight volume and operational measures with year-based filtering and clear definitions for every metric. Final metrics, dimensions, refresh expectations, and access controls require stakeholder confirmation. `dashboards/dashboard_queries.sql` is a placeholder, not a query against assumed tables.

## Repository structure

```text
notebooks/       Bronze, Silver, and Gold implementation entry points
pipelines/       Reserved locations for job configuration and parameters
sql/             Layer validation and Gold query placeholders
dashboards/      Dashboard query and setup documentation
validation/      Reconciliation script placeholders
config/          Non-secret environment configuration
docs/            Architecture, loading design, data dictionary, and plan
tests/           Focused test placeholders for each layer
screenshots/     Reserved for approved project screenshots
```

## Execution instructions

This repository is not yet a runnable production pipeline. Before execution, confirm the Databricks workspace and permissions, source availability and schema, target catalog/schema/table names, approved processing years (especially 2003), merge keys, and deployment approach. Then implement and review the layer notebooks and pipeline configuration, deploy to a non-production environment, and run tests and validation before scheduling jobs. Do not place credentials in the repository; use the workspace's approved secret-management and identity mechanisms.

## Validation approach

Run unit tests for transformation logic with representative fixtures, then run controlled workspace-level checks for each approved year. Compare row counts and agreed checksums or key aggregates across layers, verify rerun behavior, and confirm that protected 2001/2002 records remain unchanged. Record validation outcomes and investigate discrepancies before promoting changes.

## Unresolved requirements

- **2003 processing status:** one requirement states that 2003 is already processed while another includes it among remaining years. The correct status and action must be confirmed; this project does not assume either.
- Confirm source schema and target catalog/schema/table names.
- Confirm Silver data-quality rules, Gold grain/merge key, dashboard metrics, and deployment/runtime settings.
