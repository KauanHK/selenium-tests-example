from src.sofascore.web_elements import SofascoreElements


class SofascoreService:

    def __init__(self, web_elements: SofascoreElements) -> None:
        self._web_elements = web_elements
    
    def goto(self) -> None:
        self._web_elements.goto()
    
    def search(self, query: str) -> None:
        self._web_elements.get_search_input().send_keys(query)
        results = self._web_elements.get_search_results()
        results[0].click()
