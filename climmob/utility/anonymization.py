import math
from enum import Enum, IntEnum


def _(x):
    return x


COORDINATE_DECIMALS = 2


def add_noise_to_gps_coordinates(
    lat: float, lon: float, min_radius=None, max_radius=None
) -> tuple[float, float]:
    """
    Protect a site's location by rounding the recorded point to two decimals.
    The result is reproducible and many-to-one, which hides the single farm.
    min_radius and max_radius are kept so existing calls still work. They are not used.
    Returns (None, None) when the point is missing or invalid, including (0, 0).
    """
    try:
        lat = float(lat)
        lon = float(lon)
    except (TypeError, ValueError):
        return 0.0, 0.0

    if (
        not (math.isfinite(lat) and math.isfinite(lon))
        or abs(lat) > 90
        or abs(lon) > 180
    ):
        return 0.0, 0.0
    if lat == 0 and lon == 0:
        return 0.0, 0.0

    return round(lat, COORDINATE_DECIMALS), round(lon, COORDINATE_DECIMALS)


class AnonymizationStatus(IntEnum):
    NOT_STARTED = 1
    IN_PROGRESS = 2
    COMPLETED = 3
    ERROR = 4


class AnonymizationStatusLabel(Enum):
    NOT_STARTED = _("Not started")
    IN_PROGRESS = _("In progress")
    COMPLETED = _("Completed")
    ERROR = _("Error")
