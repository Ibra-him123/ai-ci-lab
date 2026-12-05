import pytest
from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_new_item():
    assert add_stock({}, "pen", 5) == {"pen": 5}


@pytest.mark.core
def test_add_existing_item():
    assert add_stock({"pen": 5}, "pen", 3) == {"pen": 8}


@pytest.mark.core
def test_remove_stock():
    assert remove_stock({"pen": 5}, "pen", 2) == {"pen": 3}


def test_remove_stock_exceeds_raises():
    with pytest.raises(ValueError):
        remove_stock({"pen": 2}, "pen", 5)


def test_low_stock_finds_items():
    stock = {"pen": 2, "book": 10, "eraser": 4}
    assert low_stock(stock, 5) == ["pen", "eraser"]


def test_low_stock_empty():
    assert low_stock({"book": 10}, 5) == []


