import contextlib
import os
from pathlib import Path

from sqlalchemy import Engine, create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import (
    Session,
    declarative_base,
    scoped_session,
    sessionmaker,
)

engine: Engine
db_session: scoped_session[Session] = scoped_session(
    sessionmaker(autocommit=False, autoflush=False)
)
_Base = declarative_base()


class DbModel(_Base):
    __abstract__ = True
    query = db_session.query_property()


def _normalise_path(database_url: str) -> Path:
    url = make_url(database_url)
    database = url.database
    if (
        url.get_backend_name() != "sqlite"
        or not database
        or database == ":memory:"
        or database.startswith("file:")
    ):
        return Path(database_url)
    database_path = Path(database)
    if not database_path.is_absolute():
        database_path_trimmed = str(database_path).lstrip("/").lstrip("\\")
        root = Path(__file__).resolve().parents[2]
        database_path = root / database_path_trimmed

    return database_path


def _assert_sql_light(database_path: Path, make_new: bool) -> None:

    with contextlib.suppress(PermissionError):
        if make_new:
            database_path.unlink(missing_ok=True)
        database_path.parent.mkdir(parents=True, exist_ok=True)


def init_db(*, make_new: bool = False) -> None:
    global engine
    orig_path = os.environ["DATABASE_URL"]
    normalised = _normalise_path(orig_path)
    url = make_url(orig_path)
    database_url = url.set(database=str(normalised))

    _assert_sql_light(normalised, make_new)

    engine = create_engine(database_url)
    db_session.configure(bind=engine)

    import homestocksystem.db.models  # noqa: F401

    _Base.metadata.create_all(bind=engine)
