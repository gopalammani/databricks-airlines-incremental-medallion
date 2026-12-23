# End-to-end Medallion Architecture

## Scope

This document describes the intended architecture for incremental onboarding of
ASA Airlines flight CSVs from 1987–2008. It is a design baseline, not a
production implementation. The source schema, workspace configuration,
catalogs, schemas, and table names remain to be confirmed.

## Data flow

1. **Source:** A job receives an explicitly approved year and reads the
   corresponding `dbfs:/databricks-datasets/asa/airlines/{year}.csv` file.
2. **Bronze:** Retain source-oriented records and attach ingestion lineage such
   as the selected year and run metadata. Append only according to an approved
   replay/duplicate policy.
3. **Silver:** Enforce the agreed data contract, normalize types and values,
   apply documented quality rules, and preserve lineage to Bronze.
4. **Gold:** Produce business-approved aggregates at a documented grain and
   update them with a Delta Lake `MERGE` using a confirmed key.
5. **Consumption:** Expose approved Gold metrics to dashboards and SQL users.

## Operational principles

- Use Delta Lake for transactional layer storage where supported by the target
  workspace.
- Parameterize year and environment; do not place secrets in source control.
- Make retries safe and observable through logging, explicit errors, and
  reconciliation checks.
- Preserve historical data. Never overwrite or delete the protected 2001 and
  2002 data.
- Treat 2003 as unresolved: one requirement says it is already processed and
  another includes it among remaining years. Do not schedule or reload 2003
  until the owner decides.

## Decisions required before implementation

Confirm the source schema and file characteristics; target workspace and
storage conventions; catalog/schema/table names; Bronze replay behavior;
Silver quality and invalid-record policy; Gold metric definitions, grain, merge
key, and correction handling; and orchestration, monitoring, and access
requirements. None are inferred by this scaffold.
