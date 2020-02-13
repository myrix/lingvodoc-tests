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

def test_import_dialeqt_dict():
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]/div[text() = 'Dashboard']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]//a[text() = 'Import Dialeqt dictionary']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Create dictionary']")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Update dictionary']")))
#TBD: add more verification points
