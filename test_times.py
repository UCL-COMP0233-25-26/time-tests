from times import time_range, compute_overlap_time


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
