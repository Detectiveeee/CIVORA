"""Application configuration and shared civic taxonomy."""

from pathlib import Path
import os

ROOT_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.getenv("CIVORA_DB_PATH", str(ROOT_DIR / "data" / "civora.db")))

ISSUE_CATEGORIES = [
    "Disruptive filming",
    "Eating where prohibited",
    "Priority seating concern",
    "Littering",
    "Queue violation",
    "Blocked entrance or doors",
    "Public disturbance",
    "Other civic issue",
]
LOCATION_TYPES = [
    "Metro station",
    "Metro train",
    "Road or footpath",
    "Public park",
    "Queue or public facility",
    "Community space",
    "Other",
]
REPORT_STATUSES = ["Submitted", "Under Review", "Reviewed", "Resolved"]
SCENARIO_CATEGORIES = [
    "Metro etiquette",
    "Priority seating",
    "Road behaviour",
    "Queue discipline",
    "Public cleanliness",
    "Shared facilities",
]
