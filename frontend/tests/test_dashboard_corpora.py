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

def test_dashboard_corpora_open():
    click_menu('Dashboard')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Corpora']/../a"))).click()
    time.sleep(1) #do not remove
    #verify My corpora
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//a[@class = 'active item' and text() = 'My corpora']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[@class = 'item' and text() = 'Available corpora']")))    
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '\"The rite of baptism\", XIX cent.']")))

def test_available_corpora():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[@class = 'item' and text() = 'Available corpora']"))).click()
    WebDriverWait(config.driver, 35).until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Glossed field materials on the Vakh dialect of Eastern Khanty (vil. Korliki, Larjak, Chehlomei 2017-2019)')]")))

#TBD: add more verification points


