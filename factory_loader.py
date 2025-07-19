import os
from factories.buyer_factory_stage1 import UIFactoryStage1
from factories.buyer_factory_stage2 import UIFactoryStage2


def get_factory(driver):
    env = os.getenv("ENV", "stage1").lower()  # default: stage1

    if env == "stage1":
        return UIFactoryStage1(driver)
    elif env == "stage2":
        return UIFactoryStage2(driver)
    else:
        raise ValueError(f"❌ Unknown ENV: {env}")