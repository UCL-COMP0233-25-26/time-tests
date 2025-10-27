from times import compute_overlap_time as cot
from times import time_range 
import pytest

def test_given_input():
    large = time_range("2010-01-12 10:00:00", "2010-01-12 12:00:00")
    short = time_range("2010-01-12 10:30:00", "2010-01-12 10:45:00", 2, 60)
    result = cot(short,large) 
    expected = [('2010-01-12 10:30:00', '2010-01-12 10:37:00'), ('2010-01-12 10:38:00', '2010-01-12 10:45:00')]
    assert result == expected


def test_time_range_not_in_oder():
    start_time = "2010-01-12 10:15:00"
    end_time = "2010-01-12 10:00:00"


    with pytest.raises(ValueError, match="Start time must be before end time"):
        time_range(start_time, end_time)