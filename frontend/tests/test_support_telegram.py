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
    cdriver().switch_to.window(cdriver().window_handles[1])
    #TBD: add more verification points

def test_telegram_page():
    text_to_verify = 'View in Telegram'
    # Telegram web preview changed its title format from "Contact @username"
    # to "View @username" sometime between the test's last green run and 2026-04.
    # Keeping in sync with whatever Telegram's web flow currently emits.
    title_to_verify = 'Telegram: View @lingvodoc_support'
    waitForXpath("//div/a[text() = '" + text_to_verify + "']")
    #verify title
    assert_equal(title_to_verify, cdriver().title)
    cdriver().close()
    cdriver().switch_to.window(cdriver().window_handles[0])
    #verify that Support@Telegram is still available 
    waitForXpath("//a/label[text() = 'Support@Telegram']")
    
