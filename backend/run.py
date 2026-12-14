import logging
from pathlib import Path

import uvicorn


LOG_PATH = Path(__file__).resolve().parent / "timing.log"


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(LOG_PATH, encoding="utf-8"),
        ],
    )


if __name__ == "__main__":
    configure_logging()
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000)
