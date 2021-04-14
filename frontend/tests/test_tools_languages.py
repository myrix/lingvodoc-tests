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

def test_open_tools_languages():
    click_menu('Tools')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Languages']/../a").click()
    time.sleep(1) #do not remove    
    waitForXpath("//span[text() = 'Uralic']", 30)
    waitForXpath("//button[text() = 'Edit']", 15)
    waitForXpath("//button[text() = 'Create']", 15)

#TBD: add more scenario Edit, Create


