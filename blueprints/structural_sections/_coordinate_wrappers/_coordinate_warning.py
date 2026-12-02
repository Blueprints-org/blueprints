"""Warning for results that are expressed in the Blueprints coordinate system instead of the sectionproperties one."""

from __future__ import annotations

import warnings
from collections.abc import Callable, Generator
from contextlib import contextmanager
from functools import wraps


class CoordinateSystemWarning(UserWarning):
    """Results are expressed in the Blueprints coordinate system, which differs from the ``sectionproperties`` one.

    This is a breaking change made in version 0.9.0. This warning will be removed in version 0.12.0.
    """


def warn_coordinate_system(name: str, stacklevel: int = 3) -> None:
    """Warn that ``name`` is expressed in the Blueprints coordinate system.

    Parameters
    ----------
    name : str
        The attribute, method or key the warning is about.
    stacklevel : int
        Stack level of the warning, by default the caller of the function that called this helper.
    """
    warnings.warn(
        f"'{name}' is expressed in the Blueprints coordinate system (x: longitudinal, y: horizontal and positive to the left, "
        "z: vertical and positive upwards), not in the sectionproperties coordinate system "
        "(x: horizontal and positive to the right, y: vertical, z: longitudinal). "
        "Names that look the same can therefore refer to a different axis or have the opposite sign. "
        "This is a breaking change made in version 0.9.0.",
        CoordinateSystemWarning,
        stacklevel=stacklevel,
    )


def coordinate_system_warning[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    """Decorate a function whose result is expressed in the Blueprints coordinate system, so calling it issues a warning."""

    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        warn_coordinate_system(f"{getattr(func, '__qualname__', func)}()", stacklevel=3)
        return func(*args, **kwargs)

    return wrapper


@contextmanager
def suppress_coordinate_system_warning() -> Generator[None]:
    """Silence :class:`CoordinateSystemWarning` for code that deliberately works in the Blueprints coordinate system."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", CoordinateSystemWarning)
        yield
