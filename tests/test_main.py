import pytest
from unittest.mock import MagicMock, patch

from src.main import main


@patch("src.main.Chrome")
@patch("src.main.SofascoreService")
def test_main(mock_sofascore_service, mock_chrome):

    mock_driver = MagicMock()
    mock_chrome.return_value.__enter__.return_value = mock_driver

    mock_service_instance = MagicMock()
    mock_sofascore_service.return_value = mock_service_instance

    with patch("builtins.input", return_value=""):
        main()

    mock_chrome.assert_called_once()
    mock_sofascore_service.assert_called_once_with(mock_driver)
    mock_service_instance.goto.assert_called_once()
    mock_service_instance.search.assert_called_once_with("Fluminense")
