import datetime
from unittest.mock import patch

from app.main import outdated_products


def test_outdated_products():
    today = datetime.date(2022, 2, 2)
    products = [
        {"name": "salmon", "expiration_date": datetime.date(2022, 2, 10),
          "price": 600, },
         {"name": "chicken", "expiration_date": datetime.date(2022, 2, 2),
          "price": 120, },
         {"name": "duck", "expiration_date": datetime.date(2022, 2, 1),
          "price": 160, }, ]

    with patch("app.main.datetime.date", wraps=datetime.date) as mock_date:
        mock_date.today.return_value = today
        assert outdated_products(products) == ["duck"]