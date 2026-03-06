# import logging
# import os
#
# def setup_logger():
#
#     log_dir = "logs"
#     os.makedirs(log_dir, exist_ok=True)
#
#     log_file = os.path.join(log_dir, "test.log")
#
#     logging.basicConfig(
#         filename=log_file,
#         level=logging.INFO,
#         format="%(asctime)s - %(levelname)s - %(message)s"
#     )
#
#     return logging.getLogger()




import logging
import os

def setup_logger():

    log_dir = os.path.join(os.getcwd(), "logs")
    os.makedirs(log_dir, exist_ok=True)

    log_file = os.path.join(log_dir, "automation.log")

    logger = logging.getLogger("automation")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, mode="a")
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )
        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger