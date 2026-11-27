import pytest

from my_project.example import normalise


def test_normalise_sums_to_one():
    assert sum(normalise([1, 2, 3])) == pytest.approx(1.0)


def test_normalise_rejects_zero_sum():
    with pytest.raises(ValueError):
        normalise([0, 0])
