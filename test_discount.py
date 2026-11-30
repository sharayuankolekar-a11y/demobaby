from discount import apply_coupon


def test_below_minimum():
    assert apply_coupon(400, "SAVE20") == 400


def test_exact_minimum_boundary():
    assert apply_coupon(500, "SAVE20") == 400.0


def test_above_minimum():
    assert apply_coupon(600, "SAVE20") == 480.0
