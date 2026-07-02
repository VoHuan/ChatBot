import logging
import sys
from datetime import datetime


def setup_logger() -> logging.Logger:
    """
    Configure application logger.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-7s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stdout,
    )

    return logging.getLogger("optisigns-sync")


logger = setup_logger()

def log_job_summary(
    *,
    started_at: datetime,
    fetched: int,
    added: int,
    updated: int,
    skipped: int,
    uploaded: int,
    vector_store_id: str,
):
    """
    Print a summary after each sync job.
    """

    finished_at = datetime.now()

    duration = finished_at - started_at

    logger.info("=" * 60)
    logger.info("OptiSigns Daily Sync Summary")
    logger.info("=" * 60)

    logger.info(f"Started At     : {started_at}")
    logger.info(f"Finished At    : {finished_at}")
    logger.info(f"Duration       : {duration}")

    logger.info("-" * 60)

    logger.info(f"Fetched        : {fetched}")
    logger.info(f"Added          : {added}")
    logger.info(f"Updated        : {updated}")
    logger.info(f"Skipped        : {skipped}")

    logger.info("-" * 60)

    logger.info(f"Uploaded Files : {uploaded}")

    logger.info("-" * 60)

    logger.info(f"Vector Store   : {vector_store_id}")

    logger.info("=" * 60)