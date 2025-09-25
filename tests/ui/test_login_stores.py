from factories.buyer_factory_stage2 import UIFactoryStage2


# os.environ["COUNTRY"] = "pl"  # опціонально, або через .env, або в CI/CD

def test_m_auction_stores(chrome_driver):
    factory = UIFactoryStage2(chrome_driver)
    login = factory.get_login_page()
    login.open()
    login.login("6737@ukr.net", "Password1")
