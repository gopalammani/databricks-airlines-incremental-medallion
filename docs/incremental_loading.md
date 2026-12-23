# Incremental loading design

This document describes the intended approach only. Production processing is
not implemented until the required data contracts and operational decisions
are approved.

## Year parameterization

Pass a single target year explicitly to each run and validate it against an
owner-approved year list. The source URI template is
`dbfs:/databricks-datasets/asa/airlines/{year}.csv`. The requested dataset
spans 1987–2008, but that range is not itself authorization to process every
year. In particular, keep the 2003 status unresolved until confirmed.

## Incremental ingestion

Read only the selected source year and record enough run/source lineage to
trace the records. Confirm file existence, schema, encoding, and source
stability before reading. Define behavior for missing files, partial input,
retries, and concurrent runs before scheduling jobs.

## Bronze append strategy

Bronze is intended to preserve source-oriented records and append approved
year batches. Before implementing writes, choose a replay and duplicate policy
that makes retries safe without replacing existing historical data. Never use
overwrite or delete behavior against the protected 2001 and 2002 data.

## Silver transformations

Apply an approved schema, type conversions, standardization, and data-quality
rules. Define how invalid records are reported or quarantined and how counts
reconcile with Bronze. Preserve source lineage. Do not assume column names or
rules before examining and approving the source contract.

## Gold MERGE strategy

Gold is intended to use Delta Lake `MERGE` for incremental aggregate updates.
The aggregation grain, business metrics, merge key, and treatment of corrected
or late-arriving source data must be approved first. Do not implement a merge
with guessed keys or a destructive full refresh.

## Idempotent processing

A rerun for the same approved source year should converge to the same intended
layer state without duplicate business records or unintended data loss. The
implementation should use a confirmed source identity and target keys,
transactional Delta writes, deterministic transformations, and explicit
reconciliation. Validate retry behavior in a non-production environment.

## Historical data preservation

Retain prior data and process only approved incremental scope. Existing 2001
and 2002 data must never be overwritten or deleted. The status of 2003 is
ambiguous in the requirements; no reload, overwrite, deletion, or scheduled
processing for 2003 is authorized by this scaffold. Historical correction or
backfill procedures require an explicit reviewed change and data-owner
approval.
