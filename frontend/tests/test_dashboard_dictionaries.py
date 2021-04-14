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

def test_dashboard_dictionaries_open():
    click_menu('Dashboard')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a").click()
    time.sleep(1) #do not remove
    #verify My dictionaries
    waitForXpath("//a[@class = 'active item' and text() = 'My dictionaries']", 30)
    waitForXpath("//a[@class = 'item' and text() = 'Available dictionaries']")    
    waitForXpath("//div[text() = 'Dictionary of Moksha language  collected by H. Paasonen']")

def test_available_dictionaries():
    waitForXpath("//a[@class = 'item' and text() = 'Available dictionaries']").click()
    waitForXpath("//div[text() = 'Dictionary of Moksha language  collected by H. Paasonen']", 35)

#TBD: add more verification points


