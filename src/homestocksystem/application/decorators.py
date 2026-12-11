import inspect
from collections.abc import Callable
from functools import wraps
from typing import Any

from flask import request
from pydantic import TypeAdapter

from homestocksystem.application import get_app


def endpoint(
    route: str,
    method: str | list[str] = "GET",
    *,
    request_body_name: str = "request_body",
) -> Callable:
    methods = [method] if isinstance(method, str) else method
    methods = [method.upper() for method in methods]

    def decorator(func: Callable) -> Callable:
        app = get_app()
        params = _get_param_types(func)

        adapter: TypeAdapter | None = None
        if request_body_name in params:
            form_type = params[request_body_name]
            adapter = TypeAdapter(form_type) if form_type else None

        @app.route(route, methods=methods)
        @wraps(func)
        def inner(*args, **kwargs):
            parsed = None
            if request.headers.get("Content-Type") == "application/json":
                parsed = _parse_json(adapter)
            elif request.headers.get("Content-Type") in [
                "application/www-form-urlencoded",
                "multipart/form-data",
            ]:
                parsed = _parse_form(adapter)
            if parsed is not None:
                kwargs[request_body_name] = parsed

            return func(*args, **kwargs)

        return inner

    return decorator


def _parse_form(adapter: TypeAdapter | None) -> Any | None:
    if adapter is None:
        return None
    parsed = adapter.validate_python(request.form.to_dict())
    return parsed


def _parse_json(adapter: TypeAdapter | None) -> Any | None:
    if adapter is None:
        return None
    return adapter.validate_python(request.get_json())


def _get_param_types(func):
    signature = inspect.signature(func)

    return {name: param.annotation for name, param in signature.parameters.items()}
