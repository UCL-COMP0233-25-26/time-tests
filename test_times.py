import pytest
from times import compute_overlap_time, time_range


@pytest.mark.parametrize("time_range_1, time_range_2, expected", [
    # Generic case: one large range, one with multiple intervals
    (
        ("2010-01-12 10:00:00", "2010-01-12 12:00:00", 1, 0),
        ("2010-01-12 10:30:00", "2010-01-12 10:45:00", 2, 60),
        [("2010-01-12 10:30:00", "2010-01-12 10:37:00"), ("2010-01-12 10:38:00", "2010-01-12 10:45:00")]
    ),
    # No overlap case
    (
        ("2010-01-12 10:00:00", "2010-01-12 12:00:00", 1, 0),
        ("2010-01-12 13:00:00", "2010-01-12 15:00:00", 1, 0),
        []
    ),
    # Both contain multiple intervals
    (
        ("2010-01-12 10:00:00", "2010-01-12 12:00:00", 2, 60),
        ("2010-01-12 10:30:00", "2010-01-12 11:30:00", 2, 60),
        [
            ("2010-01-12 10:30:00", "2010-01-12 10:59:30"),
            ("2010-01-12 11:00:30", "2010-01-12 11:30:00")
        ]
    ),
    # One range ends when the other starts
    (
        ("2010-01-12 10:00:00", "2010-01-12 11:00:00", 1, 0),
        ("2010-01-12 11:00:00", "2010-01-12 12:00:00", 1, 0),
        []
    ),
])
def test_compute_overlap_time(time_range_1, time_range_2, expected):
    """Test compute_overlap_time with various time range configurations"""
    range1 = time_range(*time_range_1)
    range2 = time_range(*time_range_2)
    assert compute_overlap_time(range1, range2) == expected


def test_backwards_time_range():
    """Test that tries to generate a time range for a date going backwards"""
    with pytest.raises(ValueError):
        time_range("2010-01-12 12:00:00", "2010-01-12 10:00:00")



