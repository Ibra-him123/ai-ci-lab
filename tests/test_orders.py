import pytest
from app.orders import order_total, parse_orders

SAMPLE = ["1,pen,10,1.50", "2,book,2,12.00"]


@pytest.mark.core
def test_parse_orders():
    orders = parse_orders(SAMPLE)
    assert len(orders) == 2


@pytest.mark.core
def test_order_total():
    orders = parse_orders(SAMPLE)
    assert order_total(orders[0]) == 15.0


def test_bad_line_raises():
    with pytest.raises(ValueError):
        parse_orders(["not,enough"])
