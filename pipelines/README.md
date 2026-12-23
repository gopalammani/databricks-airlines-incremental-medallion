# Pipeline configuration

This directory is reserved for Databricks Jobs / Workflows configuration and
parameter definitions. No job or pipeline is defined yet.

TODO:

- Confirm the deployment mechanism and target workspace.
- Define a required year parameter and allowlist only data-owner-approved years.
- Resolve whether 2003 has already been processed before including it.
- Configure the source and destination using workspace configuration, not
  embedded credentials or unconfirmed catalog/schema/table names.
- Specify retry, concurrency, notification, and operational ownership policies.

Keep configuration changes reviewable and do not create duplicate jobs.
