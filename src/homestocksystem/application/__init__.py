"""General funcs for initialising the application"""

from flask import Flask

_app: Flask


def create_app(
    name: str, /, *, template_folder: str = "templates", static_folder: str = "static"
) -> None:
    global _app
    _app = Flask(name, template_folder=template_folder, static_folder=static_folder)


def get_app() -> Flask:
    return _app


def add_error_handlers() -> None:
    from homestocksystem.application import _error_handlers  # noqa: F401


def add_database(*, make_new: bool = False, seed_db: bool = False) -> None:
    from homestocksystem.db import database

    database.init_db(make_new=make_new)
    if seed_db:
        from homestocksystem.db import seeding

        seeding.seed_db()

    @_app.teardown_appcontext
    def shutdown_session(exception=None):
        database.db_session.remove()
