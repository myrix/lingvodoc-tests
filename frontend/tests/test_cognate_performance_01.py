#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

string_to_search = 'два'
def test_cognate_performance():
    # https://github.com/ispras/lingvodoc-react/issues/518
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/2639/4200/perspective/2639/4204/edit")
    time.sleep(5) #do not remove
    search_for(string_to_search)
    time.sleep(1) #do not remove
    #wait for 1 entry to be found
    waitForXpath("//td//span[text()='" + string_to_search + "']", 8)
    #click Cognates button for this entry
    waitForXpath("//td//button[text() = 'Cognates']").click()
    #verify that it does not take too much time to open dialog (10 sec)
    waitForXpath("//div[@class = 'header' and text() = 'Grouping tag']", 10)
    waitForXpath("//span[text() = 'Uralic etymological dictionary']")
    click_button_in_dialog('Cancel')


