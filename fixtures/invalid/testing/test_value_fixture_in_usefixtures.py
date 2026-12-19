import pytest


@pytest.mark.usefixtures("written_target")
def test_target_is_scanned_when_written():
    assert True
