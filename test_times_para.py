from times import time_range, compute_overlap_time
import pytest
import yaml


with open('fixture.yaml', 'r') as f:
    fixtures = yaml.safe_load(f)
f.close()
params = []
for name in fixtures['tests'].keys():
    fixture = fixtures['tests'][name]
    range_1 = time_range(*fixture['range_1'])
    range_2 = time_range(*fixture['range_2'])
    expected = [tuple(e) for e in fixture['expected']]
    params.append(pytest.param(range_1,range_2,expected))


@pytest.mark.parametrize("range_1,range_2, expected", params)
def test_eval(range_1,range_2, expected):
    assert compute_overlap_time(range_1,range_2) == expected
