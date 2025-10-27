from times import time_range, compute_overlap_time
import pytest

def test_given_input():
    large = time_range("2010-01-12 10:00:00", "2010-01-12 12:00:00")
    short = time_range("2010-01-12 10:30:00", "2010-01-12 10:45:00", 2, 60)
    expected =  [('2010-01-12 10:30:00', '2010-01-12 10:37:00'), ('2010-01-12 10:38:00', '2010-01-12 10:45:00')]
    assert compute_overlap_time(large, short) == expected

def test_no_overlap():
    range_1 = time_range("2010-01-12 10:00:00", "2010-01-12 12:00:00")
    range_2 = time_range("2010-01-12 13:00:00", "2010-01-12 14:00:00")
    expected = []
    assert compute_overlap_time(range_1, range_2) == expected

def test_several_intervals():
    large = time_range("2010-01-12 10:00:00", "2010-01-12 12:01:00", 2, 60)
    short = time_range("2010-01-12 11:00:00", "2010-01-12 13:01:00", 2, 60)
    expected = [('2010-01-12 11:01:00', '2010-01-12 12:00:00')]
    assert compute_overlap_time(large, short) == expected

def test_edge_case():
    range_1 = time_range("2010-01-12 10:00:00", "2010-01-12 12:00:00")
    range_2 = time_range("2010-01-12 12:00:00", "2010-01-12 14:00:00")
    expected = []
    assert compute_overlap_time(range_1, range_2) == expected

def test_time_range_in_order():
    start_time  = "2010-01-12 13:00:00"
    end_time = "2010-01-12 12:00:00"
    
    with pytest.raises(ValueError, match="End time occurs before start time!"):
        time_range(start_time, end_time)