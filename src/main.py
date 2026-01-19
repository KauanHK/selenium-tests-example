from selenium.webdriver import (
    Chrome,
    ChromeOptions,
    ChromeService,
)

from src.sofascore.service import SofascoreService


def main() -> None:

    options = ChromeOptions()
    options.add_argument("--start-maximized")

    with Chrome(
        service=ChromeService(),
        options=options,
    ) as driver:
        
        service = SofascoreService(driver)
        service.goto()
        service.search("Fluminense")

        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
