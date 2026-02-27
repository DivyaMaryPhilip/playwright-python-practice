import re
from playwright.sync_api import Page
from pages.login_dashboard_page import LoginPage
from pages.home_page import HomePage

def test_login(page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    #Create object of the class
    login_page = LoginPage(page)
    home_page = HomePage(page)
    
    login_page.login("Admin","admin123")
    home_page.is_upgrade_button_visible()
    home_page.click_performance()
    home_page.click_dashboard()