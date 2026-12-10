from flask import Flask, redirect, request, url_for
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError


def add_error_handlers(app: Flask):
    @app.errorhandler(ValidationError)
    def _handle_validation_error(e: ValidationError):
        """Formats ValidationError as a redirect to self."""
        errors = {}

        for error in e.errors():
            field = error["loc"][0]
            errors[field] = error["msg"]

        return redirect(request.referrer or url_for("index_page"))

    @app.errorhandler(IntegrityError)
    def _handle_integrity_error(e: IntegrityError):
        """Formats IntegrityError as a redirect to self."""
        errors = {}
        error_code = getattr(e.orig, "sqlite_errorcode", None)
        if error_code is not None:
            errors["sql_error_code"] = error_code
        else:
            errors["error"] = "unknown"

        return redirect(request.referrer or url_for("index_page"))
