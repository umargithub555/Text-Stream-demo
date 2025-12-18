import logging
import sys

def setup_logging(level=logging.INFO):
    """Configures the logging for the application."""
    logging.basicConfig(
        level=level,
        format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    # Silence some noisy libraries if necessary
    logging.getLogger('websockets').setLevel(logging.INFO)
