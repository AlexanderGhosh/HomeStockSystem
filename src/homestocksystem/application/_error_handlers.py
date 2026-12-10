from flask import render_template, request
from pydantic import ValidationError

from homestocksystem.application import get_app


@get_app().errorhandler(ValidationError)
def _handle_validation_error(e: ValidationError):
    """Converts pydantic validation errors into 400."""
    errors = {}

    for error in e.errors():
        field = error["loc"][0]
        errors[field] = error["msg"]

    return render_template("products.jinja", errors=errors, form_data=request.form), 400
