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

def test_open_tools_distance_map():
    click_menu('Tools')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Distance map']/../a"))).click()
    time.sleep(1) #do not remove    
    WebDriverWait(config.driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = 'Select a dictionary for analysis']")))

#TBD: add more scenario


