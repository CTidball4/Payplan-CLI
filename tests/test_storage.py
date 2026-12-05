import pytest

from storage import load_settings, save_settings, DEFAULT_SETTINGS


def test_save_and_load_settings(tmp_path):
    file_path = tmp_path / "test_budget.json"

    settings = {
        **DEFAULT_SETTINGS,
        "paycheck": "1950.00",
        "weekly_spending": "100.00",
        "recurring_bills": {
            "car payment": "400.00"
        },
        "current_savings": "3000.00",
        "savings_goal": "20000.00"
    }

    save_settings(settings, file_path)

    assert load_settings(file_path) == settings


def test_missing_data_file(tmp_path):
    file_path = tmp_path / "missing.json"

    assert load_settings(file_path) == DEFAULT_SETTINGS


def test_corrupted_json_file(tmp_path):
    file_path = tmp_path / "corrupted.json"

    file_path.write_text("invalid json", encoding="utf-8")

    with pytest.raises(ValueError):
        load_settings(file_path)


def test_invalid_data_structure(tmp_path):
    file_path = tmp_path / "invalid.json"

    file_path.write_text("[]", encoding="utf-8")

    with pytest.raises(ValueError):
        load_settings(file_path)


def test_load_older_settings(tmp_path):
    file_path = tmp_path / "old_budget.json"

    file_path.write_text(
        '{"paycheck": "1950.00"}',
        encoding="utf-8"
    )

    settings = load_settings(file_path)

    assert settings["paycheck"] == "1950.00"
    assert settings["pay_periods"] == 26
    assert settings["recurring_bills"] == {}
    assert settings["savings_goal"] == "0.00"
