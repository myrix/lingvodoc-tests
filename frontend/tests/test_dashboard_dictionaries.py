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
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a"))).click()
    time.sleep(1) #do not remove
    #verify My dictionaries
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//a[@class = 'active item' and text() = 'My dictionaries']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[@class = 'item' and text() = 'Available dictionaries']")))    
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Dictionary of Moksha language  collected by H. Paasonen']")))

def test_available_dictionaries():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[@class = 'item' and text() = 'Available dictionaries']"))).click()
    WebDriverWait(config.driver, 35).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Dictionary of Moksha language  collected by H. Paasonen']")))

#TBD: add more verification points


