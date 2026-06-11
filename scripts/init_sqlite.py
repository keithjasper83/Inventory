from src.database import engine, Base
from src.models import *
import logging

logger = logging.getLogger(__name__)

def init_db():
    logger.info("Creating tables for SQLite...")
    Base.metadata.create_all(bind=engine)
    logger.info("Tables created.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    init_db()
