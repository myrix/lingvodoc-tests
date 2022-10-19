#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *

def test_open_tools_storage():
    submenu('Tools', 'Library of linguistic maps')
    time.sleep(1) #do not remove
    #verify that page is opened
    config.driver.switch_to.window(config.driver.window_handles[1])  
    #TBD: add more verification points
    maps_storage = 'Хранилище карт'
    waitForXpath("//div/h1[text() = '" + maps_storage + "']", 15)

maps_storage = 'Карта 3.3 Дифтонг ei'
def test_storage_diftong_ei():
    waitForXpath("//div[@id = 'wiki-wrapper']//ul//li/p/strong/a[text() = '" + maps_storage + "']", 15)

def test_open_search_results_for_map():
    element = waitForXpath("//p/strong/a[text() = '" + maps_storage + "']")
    # Modifying the link so that it leads to the testing server, then going there.
    url = (
        urllib.parse.urlparse(element.get_attribute('href'))
            ._replace(netloc = urllib.parse.urlparse(server_url).netloc)
            .geturl())
    config.driver.execute_script("arguments[0].href = '{}'".format(url), element)
    element.click()
    #verify
    element = waitForXpath("//div[contains(text(),'Found')]", 15)
    assert_in('Found', element.text)
    assert_in('results,', element.text)
    assert_in('on map', element.text)
    waitForXpath("//div[contains(text(),'Link to search results:')]", 15)

def test_close_storage_page():
    config.driver.close()
    config.driver.switch_to.window(config.driver.window_handles[0])
    waitForXpath("//a/label[text() = 'Library of linguistic maps']")


