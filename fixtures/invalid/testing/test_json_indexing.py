import json

from fixtures.valid.models import Item


def test_item_keeps_its_name_when_serialized(response) -> None:
    item = Item(name="pen", unit_price=1.0, quantity=1)

    assert response.json()["name"] == json.loads(item.model_dump_json())["name"]
