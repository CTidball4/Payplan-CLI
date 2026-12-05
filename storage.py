
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "budget_data.json"

DEFAULT_SETTINGS = {
    "paycheck": "0.00",
    "monthly_bills": "0.00",
    "weekly_spending": "0.00",
    "pay_periods": 26,
    "recurring_bills": {},
    "current_savings": "0.00",
    "savings_goal": "0.00"
}


def load_settings(path=DATA_FILE):
    """Load saved financial settings from a JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid budget data.")

        return {**DEFAULT_SETTINGS, **data}

    except FileNotFoundError:
        return DEFAULT_SETTINGS.copy()

    except json.JSONDecodeError as exc:
        raise ValueError("The saved budget file is corrupted.") from exc


def save_settings(settings, path=DATA_FILE):
    """Save financial settings to a JSON file."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(settings, file, indent=4)
