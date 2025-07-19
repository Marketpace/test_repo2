import os
from factories.buyer_factory_stage1 import UIFactoryStage1
from factories.buyer_factory_stage2 import UIFactoryStage2
import configparser
import os

# Зчитуємо COUNTRY лише один раз
# написали окремо в змінну щоб не дулювати в двух нижніх методах
# метод get_country - йде в бейс пейдж
# _country = os.getenv("COUNTRY", "ua").lower()




def get_factory(driver):
    # env = os.getenv("ENV", "stage1").lower()  # default: stage1
    #
    # if env == "stage1":
    #     return UIFactoryStage1(driver)
    # elif env == "stage2":
    #     return UIFactoryStage2(driver)
    # else:
    #     raise ValueError(f"❌ Unknown ENV: {env}")



    config = configparser.ConfigParser()
    config.read('C:/Users/hbilo/Desktop/P/pythonProject1/Config/config.ini')

    env = os.getenv("ENV", "stage2").lower()
    country = os.getenv("COUNTRY", "pl").lower()
    key = f"{env}_{country}" if f"{env}_{country}" in config['urls'] else country

    url = config['urls'][key]
    print("використовуємо факторі лоадер")
    if env == "stage1":
        return UIFactoryStage1(driver, url)
    elif env == "stage2":
        return UIFactoryStage2(driver, url)
    else:
        raise ValueError(f"❌ Unknown ENV: {env}")


# def get_country():
#     return _country