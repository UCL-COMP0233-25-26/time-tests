from times import iss_passes
from unittest.mock import Mock, patch
import requests

def test_build_default_params():

    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "passes": [
            {"startUTC": 1700000000, "endUTC": 1700000600},
            {"startUTC": 1700001200, "endUTC": 1700001800}
            ]
        }
    
    with patch('requests.get', return_value=fake_response) as mock_get:
        result = iss_passes()

        mock_get.assert_called_with(
            "https://api.n2yo.com/rest/v1/satellite/visualpasses/25544/0/0/0/10/50/50&apiKey=33Q884-HFUV8K-SCS3LG-55CU")
        
        assert len(result) == 2
        assert result[0] == [("2023-11-14 22:13:20", "2023-11-14 22:23:20")]
        assert result[1] == [("2023-11-14 22:33:20", "2023-11-14 22:43:20")]