from fixtures.valid.models import Item


def test_item_is_free_when_price_is_zero() -> None:
    item = Item(name="pen", unit_price=0.0, quantity=1)

    assert (item.unit_price == 0) is True
