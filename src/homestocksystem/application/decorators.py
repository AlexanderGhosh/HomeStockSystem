from functools import wraps

from flask import request
from pydantic import TypeAdapter

from homestocksystem.application import app


def endpoint[T](
    route: str,
    method: str | list[str] = "GET",
    *,
    form_type: type[T] | None = None,
):
    methods = [method] if isinstance(method, str) else method
    adapter = TypeAdapter(form_type) if form_type else None

    def decorator(func):
        @app().route(route, methods=methods)
        @wraps(func)
        def inner(*args, **kwargs):
            if adapter is not None:
                parsed = adapter.validate_python(request.form.to_dict())
                kwargs["request_body"] = parsed

            return func(*args, **kwargs)

        return inner

    return decorator
