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

def test_open_tools_storage():
    click_menu('Tools')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Storage']/../a"))).click()
    time.sleep(1) #do not remove
    #verify that page is opened
    config.driver.switch_to_window(config.driver.window_handles[1])  
    #TBD: add more verification points
    maps_storage = u'Хранилище карт'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/h1[text() = '" + maps_storage + "']")))

maps_storage = u'Карта 3.3 Дифтонг ei'
def test_storage_diftong_ei():
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[@id = 'wiki-wrapper']//ul//li/p/strong/a[text() = '" + maps_storage + "']")))

def test_open_search_results_for_map():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//p/strong/a[text() = '" + maps_storage + "']"))).click()
    #verify
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))
    assert_in('Found', element.text)
    assert_in('results on map', element.text)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Link to search results:')]")))

def test_close_storage_page():
    config.driver.close()
    config.driver.switch_to_window(config.driver.window_handles[0])
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Storage']")))


