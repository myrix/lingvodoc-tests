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

def test_help():
    click_menu('Support')
    time.sleep(1) #do not remove
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Help']/../a", 3).click()
    #verify that page is opened
    config.driver.switch_to_window(config.driver.window_handles[1])
    time.sleep(1) #do not remove specific for chrome
    #TBD: add more verification points

def test_help_general():
    registration = u'Регистрация в системе'
    waitForXpath("//li/a[text() = '" + registration + "']", 15).click()
    config.driver.close()
    config.driver.switch_to_window(config.driver.window_handles[0])
    #verify that Help is still is available 
    waitForXpath("//div/p[text() = 'Help']")
    waitForXpath("//a[@href = 'https://github.com/ispras/lingvodoc-react/wiki']")

#TBD: add more tests for
#check all links
