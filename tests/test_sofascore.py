import pytest
from unittest.mock import MagicMock, patch
from src.sofascore.service import SofascoreService
from src.sofascore.web_elements import SofascoreElements


class TestSofascoreServiceUnit:
    
    @pytest.fixture
    def mock_web_elements(self) -> MagicMock:
        """Cria um mock do SofascoreElements"""        
        return MagicMock()
    
    @pytest.fixture
    def service(self, mock_web_elements) -> SofascoreService:
        return SofascoreService(web_elements=mock_web_elements)
    
    def test_goto(
        self,
        service: SofascoreService,
        mock_web_elements: MagicMock,
    ):
        """Testa se goto chama driver.get com URL correta"""
        service.goto()
        mock_web_elements.goto.assert_called_once()
    
    def test_search(
        self,
        service: SofascoreService,
        mock_web_elements: MagicMock,
    ):
        """Testa se search envia a query para o input"""

        # Execução com mock
        query = "Fluminense"
        service.search(query)

        # Buscou o elemento de pesquisa
        mock_web_elements.get_search_input.assert_called_once()
        
        # Enviou a query correta
        mock_web_elements.get_search_input.return_value.send_keys.assert_called_once_with(query)
        
        # Buscou os resultados de pesquisa
        mock_web_elements.get_search_results.assert_called_once()

        # Clicou no primeiro resultado
        mock_web_elements.get_search_results.return_value[0].click.assert_called_once()


class TestSofascoreWebElements:

    @pytest.fixture
    def mock_driver(self) -> MagicMock:
        """Cria um mock do WebDriver"""        
        return MagicMock()
    
    @pytest.fixture
    def web_elements(self, mock_driver) -> SofascoreElements:
        return SofascoreElements(driver=mock_driver)
    
    def test_goto(
        self,
        web_elements: SofascoreElements,
        mock_driver: MagicMock,
    ):
        """Testa se goto chama driver.get com URL correta"""

        web_elements.goto()
        mock_driver.get.assert_called_once_with("https://www.sofascore.com/")

    @patch(
        "src.sofascore.web_elements.WebDriverWait",
        return_value=MagicMock(),
    )
    def test_get_search_input(
        self,
        mock_webdriver_wait: MagicMock,
        web_elements: SofascoreElements,
        mock_driver: MagicMock,
    ):
        """Testa se get_search_input busca o elemento corretamente"""

        # Execução com mock
        web_elements.get_search_input(timeout=5)

        # Verifica se WebDriverWait foi chamado corretamente
        mock_webdriver_wait.assert_called_once_with(mock_driver, 5)
