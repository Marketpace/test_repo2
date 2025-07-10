from Pages.MyAccountPage import MyAccountPage
import time
import pytest
from Pages.HomePageLocators import HomePageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Functions.NextBidAuction import NextBidAuction
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Functions.AssertsAuctionNoSuper import AssertsAuctionNoSuper
from Functions.AssertOrderStatus import AssertOrderStatus
from datetime import datetime
import time
from Pages.FiltersSellerDashboardOrdersPageLocators import FiltersSellerDashboardOrdersPageLocators


def test_m_filter_order_date(driver):
    filters = FiltersSellerDashboardOrdersPageLocators(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(1)
    filters.do_click(HomePageLocators.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    time.sleep(3)
    today = datetime.today()
    today_str = today.strftime('%Y-%m-%d')  # Формат дати "рік-місяць-день", наприклад "2023-04-05"
    print(today)
    print(today_str)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Purchased_On_from)
#    filters.do_click(FiltersSellerDashboardOrdersPageLocators.today)
#    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Purchased_On_to)
#    filters.do_click(FiltersSellerDashboardOrdersPageLocators.today)
#    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Apply_Filters)

    filters.select_date(datetime(2025, 4, 15))
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Purchased_On_to)
    filters.select_date(datetime(2025, 4, 15))
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Apply_Filters)
    time.sleep(3)




