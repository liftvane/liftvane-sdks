# M0-05 sample: replaced by MurmurHash3 bucketing and the shared vectors in spec/ (M2).
from liftvane.bucket import bucket


def test_stable_and_in_range():
    b = bucket("visitor-1", 100)
    assert b == bucket("visitor-1", 100)
    assert 0 <= b < 100
