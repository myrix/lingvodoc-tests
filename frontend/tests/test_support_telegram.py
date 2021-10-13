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

def test_telegram():
    submenu(Support, 'Support@Telegram')
    #verify that page is opened
    config.driver.switch_to_window(config.driver.window_handles[1])
    time.sleep(1) #do not remove specific for chrome
    #TBD: add more verification points

def test_telegram_page():
    text_to_verify = 'View in Telegram'
    title_to_verify = 'Telegram: Contact @lingvodoc_support'
    waitForXpath("//div/a[text() = '" + text_to_verify + "']")
    #verify title
    assert_equal(title_to_verify, config.driver.title)
    config.driver.close()
    config.driver.switch_to_window(config.driver.window_handles[0])
    
