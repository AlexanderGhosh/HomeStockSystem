import os

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import (
    DeclarativeMeta,
    Session,
    declarative_base,
    scoped_session,
    sessionmaker,
)

engine: Engine
db_session: scoped_session[Session]
Base: type[DeclarativeMeta]


def init_db():
    global engine, db_session, Base
    engine = create_engine(os.environ["DATABASE_URL"])
    db_session = scoped_session(
        sessionmaker(autocommit=False, autoflush=False, bind=engine)
    )
    Base = declarative_base()
    Base.query = db_session.query_property()


    Base.metadata.create_all(bind=engine)
