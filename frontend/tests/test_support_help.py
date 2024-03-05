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
    submenu(Support, 'Help')
    #verify that page is opened
    cdriver().switch_to.window(cdriver().window_handles[1])
    #TBD: add more verification points

def test_help_general():
    registration = 'Регистрация в системе'
    waitForXpath("//li/a[text() = '" + registration + "']", 15).click()
    cdriver().close()
    cdriver().switch_to.window(cdriver().window_handles[0])
    #verify that Help is still available 
    waitForXpath("//a/label[text() = 'Help']")
    waitForXpath("//a[@href = 'https://github.com/ispras/lingvodoc-react/wiki']")

#TBD: add more tests for
#check all links
