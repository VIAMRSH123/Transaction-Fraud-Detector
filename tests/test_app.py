import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)  # app.py loads the pickles and CSV via relative paths

import app as app_module  # noqa: E402


@pytest.fixture()
def client():
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def post(client, time, amount):
    return client.post("/", data={"time": time, "amount": amount}).get_data(as_text=True)


def test_home_renders_totals_from_csv(client):
    resp = client.get("/")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    for label, value in (("Total Transactions", 60), ("Fraudulent", 8), ("Legitimate", 52)):
        assert f"<h2>{label}</h2>" in html
        assert f"<p>{value}</p>" in html


def test_home_lists_eight_alert_rows(client):
    html = client.get("/").get_data(as_text=True)
    assert html.count("TXN10") == 8


def test_high_amount_late_time_is_flagged(client):
    # amount > 180 and time > 45 are two rule votes, enough on their own.
    assert "FRAUD ALERT DETECTED" in post(client, "50", "500")


def test_low_amount_early_time_is_legitimate(client):
    assert "LEGITIMATE TRANSACTION" in post(client, "1", "5")


def test_single_rule_vote_is_not_enough(client):
    # Only the amount rule fires; the model does not vote fraud here.
    assert "LEGITIMATE TRANSACTION" in post(client, "10", "500")


@pytest.mark.parametrize("time,amount,message", [
    ("abc", "10", "must be numbers"),
    ("10", "", "must be numbers"),
    ("nan", "10", "finite"),
    ("10", "inf", "finite"),
    ("-1", "10", "cannot be negative"),
    ("10", "-5", "cannot be negative"),
])
def test_bad_input_returns_200_with_message(client, time, amount, message):
    resp = client.post("/", data={"time": time, "amount": amount})
    assert resp.status_code == 200
    assert message in resp.get_data(as_text=True)


def test_missing_fields_do_not_crash(client):
    resp = client.post("/", data={})
    assert resp.status_code == 200
    assert "must be numbers" in resp.get_data(as_text=True)


def test_parse_amount_fields_accepts_valid_numbers():
    assert app_module.parse_amount_fields("3", "4.5") == (3.0, 4.5, None)
