from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATABASE_PATH = (
    BASE_DIR / "moderna_erp.sqlite3"
)

class Config:


    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{DATABASE_PATH}"

    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False