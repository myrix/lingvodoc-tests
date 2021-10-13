#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *

def test_requests_organization_users():
    logout()
    login(admin, password)
    #Administrator->Requests
    click_submenu_command(admin_name, 'Requests')
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='active item' and text() = 'Dictionaries']")
    #make active Organization users
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='item' and text() = 'Organization users']").click()
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='active item' and text() = 'Organization users']")
    #verify table header
    waitForXpath("//th[text()='User']") #478
    
#TBD: more actions




