import logging
import os

def setup_logger():
    log_path = "logs/provisioning.log"
    os.makedirs(os.path.dirname(log_path), exist_ok=True)

    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger("infra_logger")

logger = setup_logger()
