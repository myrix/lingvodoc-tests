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

def test_open_maps_storage():
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Maps']"))).click()
    #select Storage submenu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Storage']"))).click()
    time.sleep(1) #do not remove
    #verify that page is opened
    config.driver.switch_to_window(config.driver.window_handles[1])  
    #TBD: add more verification points
    maps_storage = u'Хранилище карт'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/h1[text() = '" + maps_storage + "']")))

def test_storage_diftong_ei():
    maps_storage = u'Карта 2.3. Дифтонг ei'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//p/strong[text() = '" + maps_storage + "']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//p/strong[text() = '" + maps_storage + "']/..//img[contains(@data-canonical-src,'ei.png')]")))

def test_close_storage_page():
    config.driver.close()
    config.driver.switch_to_window(config.driver.window_handles[0])
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Maps']")))

#TBD: add more tests for verification maps
