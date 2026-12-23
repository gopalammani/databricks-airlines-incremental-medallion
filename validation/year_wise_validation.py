"""Starter for year-scoped reconciliation and processing-status checks.

TODO: Use only explicitly approved years; keep the 2003 status unresolved until
the data owner confirms whether it has already been processed.
"""

import logging

logger = logging.getLogger(__name__)


def main() -> None:
    """Implement year-level checks after the approved year list is known."""
    raise NotImplementedError("Year-wise validation is not implemented yet.")


if __name__ == "__main__":
    main()
