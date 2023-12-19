#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
sys.path.append('./config')
import config
from config import *

href_01 = '/dictionary/4839/14/perspective/4839/113/edit'
language_01 = 'алабугатско-ногайский'

# Currently as far as I know we no longer work on revitalization features, skipping everything.

def test_revital_link():
    raise SkipTest

    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/4839/1/perspective/4839/2/publish")
    time.sleep(5) #do not remove
    waitForXpath("//th//li/label[contains(text(), 'Number of the languages')]", 15)
    waitForXpath("//a[contains(@href, '" + href_01 + "')]")

def test_revital_checkbox():
    raise SkipTest

    #verify checkbox is unselected #667
    waitForXpath("//a[contains(@href, '" + href_01 + "')]/../../div[contains(@class, 'ui fitted checkbox')]")
    #click a checkbox (to activate all checkboxes)
    waitForXpath("//table//tr[1]/th/div").click()
    time.sleep(1)
    #verify checkbox is selected
    waitForXpath("//a[contains(@href, '" + href_01 + "')]/../../div[contains(@class, 'ui checked fitted checkbox')]")
    #unselect all checkboxes
    waitForXpath("//table//tr[1]/th/div").click()
    time.sleep(1)
    #verify checkbox is unselected
    waitForXpath("//a[contains(@href, '" + href_01 + "')]/../../div[contains(@class, 'ui fitted checkbox')]")


#TBD: 
# click href link #690
