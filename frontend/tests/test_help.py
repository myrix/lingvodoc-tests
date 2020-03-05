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
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = 'Help']"))).click()
    #verify that page is opened
    config.driver.switch_to_window(config.driver.window_handles[1])
    time.sleep(1) #do not remove specific for chrome
    #TBD: add more verification points

def test_help_general():
    registration = u'Регистрация в системе'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/a[text() = '" + registration + "']"))).click()

    config.driver.close()
    config.driver.switch_to_window(config.driver.window_handles[0])
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = 'Help']")))

#TBD: add more tests for
#check all links
