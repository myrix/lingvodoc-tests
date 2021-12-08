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

def test_open_tools_translations():
    logout()
    login(admin,password)
    #login as admin
    submenu('Tools', 'Edit interface translations')
    time.sleep(1) #do not remove
    #verify menu
    waitForXpath("//div/a[text() = 'Perspective']")

#TBD: add more verification points



