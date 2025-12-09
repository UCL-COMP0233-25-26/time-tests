from times import time_range, compute_overlap_time
import pytest

def test_given_input():
    # 这是原来 __main__ 里用的输入
    large = time_range("2010-01-12 10:00:00", "2010-01-12 12:00:00")
    short = time_range("2010-01-12 10:30:00", "2010-01-12 10:45:00", 2, 60)

    # 运行我们要测试的函数
    result = compute_overlap_time(large, short)

    # 这是根据程序逻辑（或者你先跑一遍 print 结果）得到的期望输出
    expected = [
        ("2010-01-12 10:30:00", "2010-01-12 10:37:00"),
        ("2010-01-12 10:38:00", "2010-01-12 10:45:00"),
    ]

    # 自动检查实际结果和期望结果是否一致
    assert result == expected

def test_no_overlap_ranges():
    """两个时间段完全不重叠时，应该没有 overlap。"""
    # 10:00–11:00 和 12:00–13:00 中间隔了一小时
    range1 = time_range("2010-01-12 10:00:00", "2010-01-12 11:00:00")
    range2 = time_range("2010-01-12 12:00:00", "2010-01-12 13:00:00")

    overlaps = compute_overlap_time(range1, range2)

    # 按我们 [start, end) 的约定，这两段之间没有任何共同时间
    assert overlaps == []


def test_multiple_intervals_each_range():
    """两个时间范围各自包含多个 interval，检查所有重叠区间。"""
    # 第一个范围：10–13 点，切成 3 段： [10–11] [11–12] [12–13]
    range1 = time_range(
        "2010-01-12 10:00:00",
        "2010-01-12 13:00:00",
        number_of_intervals=3,
    )

    # 第二个范围：11–14 点，切成 3 段： [11–12] [12–13] [13–14]
    range2 = time_range(
        "2010-01-12 11:00:00",
        "2010-01-12 14:00:00",
        number_of_intervals=3,
    )

    overlaps = compute_overlap_time(range1, range2)

    # 只有 [11–12] 和 [12–13] 这两段真正有重叠
    expected = [
        ("2010-01-12 11:00:00", "2010-01-12 12:00:00"),
        ("2010-01-12 12:00:00", "2010-01-12 13:00:00"),
    ]
    assert overlaps == expected


def test_adjacent_ranges_touch_at_endpoint():
    """两个时间段首尾相接（一个结束时间等于另一个开始时间）时，不算重叠。"""
    range1 = time_range("2010-01-12 10:00:00", "2010-01-12 11:00:00")
    range2 = time_range("2010-01-12 11:00:00", "2010-01-12 12:00:00")

    overlaps = compute_overlap_time(range1, range2)

    # 按 [start, end) 约定，只在端点相接，不共享任何正长度时间 → 没有 overlap
    assert overlaps == []


def test_time_range_raises_on_backwards_interval():
    """end_time 早于 start_time 时，time_range 应该抛出 ValueError。"""
    with pytest.raises(ValueError, match="end_time must be after start_time"):
        time_range(
            "2010-01-12 12:00:00",  # start_time
            "2010-01-12 10:00:00",  # end_time 倒着
        )