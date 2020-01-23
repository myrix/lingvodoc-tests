# -*- coding: utf-8 -*-
import time, os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
import locale_config
from locale_config import *
from selenium.common.exceptions import TimeoutException

portal_server_url = os.environ.get("PORTAL_SERVER_URL")
if portal_server_url != None:
    server_url = portal_server_url
else:
    server_url = "http://83.149.198.62"

locale_option = "--lang=" + locale
if locale == 'en':
    language_tag = "en-US, en"
else:
    language_tag = "ru-RU, ru"

platfrom = "windows"
driver = None
browser = os.environ.get("SELENIUM_BROWSER")

def setup_module():
    global driver
    global browser
    browser = os.environ.get("SELENIUM_BROWSER")
    chrome_options = Options()
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--window-size=1920x1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument(locale_option)

    if browser == "firefox":
        capabilities = webdriver.DesiredCapabilities().FIREFOX
        capabilities['acceptInsecureCerts'] = True
        profile = webdriver.FirefoxProfile()
        profile.set_preference('intl.accept_languages', language_tag)
        profile.set_preference('dom.webnotifications.enabled', False)
        driver = webdriver.Firefox(firefox_profile=profile, capabilities=capabilities)

    else:
        capabilities = webdriver.DesiredCapabilities().CHROME
        capabilities['acceptSslCerts'] = True
        driver = webdriver.Chrome(desired_capabilities=capabilities, chrome_options=chrome_options)

    driver.implicitly_wait(4)
    driver.maximize_window()
    driver.delete_all_cookies()
    driver.get(server_url)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "(//div[@id='root'])")))
    

def teardown_module():
    driver.quit()

def maps_search(search_string):
    search_element = WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search String']")))
    search_element.clear()
    search_element.send_keys(search_string)
    WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Search']"))).click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))