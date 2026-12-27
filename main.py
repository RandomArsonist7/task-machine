
from app.database import initialize_database, migrate_database
from app.ui import run_app


if __name__ == "__main__":
    initialize_database()
    migrate_database()
    run_app()
