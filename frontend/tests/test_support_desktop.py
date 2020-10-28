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

def test_desktop_open():
    click_menu('Support')
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Desktop']/../a"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '1. Lingvodoc-desktop 0.9.9 (2012-2016)']")))
    #verify that page is opened
    #TBD: add more verification points

#TBD: add more tests
#check all links
