import os

import dotenv

from homestocksystem.application import (
    add_database,
    create_app,
    get_app,
)
from homestocksystem.application.error_handlers import add_error_handlers
from homestocksystem.routes import load_routes

dotenv.load_dotenv()
deployment_env = os.environ.get("ENVIRONMENT")


def main() -> int:
    app = create_app(
        "HomeStockSystem",
        template_folder=r"C:\Users\AGWDW\PycharmProjects\HomeStockSystem\src\templates",
        static_folder=r"C:\Users\AGWDW\PycharmProjects\HomeStockSystem\src\static",
    )
    add_error_handlers(app)
    add_database(make_new=deployment_env == "local", seed_db=deployment_env == "local")
    load_routes()

    run_config = (
        {}
        if deployment_env != "local"
        else {
            "debug": True,
            "use_reloader": False,  # prevents the app being loaded twice at start up
        }
    )
    get_app().run(**run_config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
