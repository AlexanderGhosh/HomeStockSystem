from homestocksystem.db.database import db_session
from homestocksystem.db.models import User


def seed_db():
    u = User()
    u.name = "test"
    u.email = "fhdsou"
    db_session.add(u)
    db_session.commit()
