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

#Tests for OLD Version of lingvodoc site

def test_old_version():
    #open the old version lingvodoc page
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//b/a[text() = ' http://old.lingvodoc.at.ispras.ru']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//p[contains(text(),'" + New_version_can_be_found + "')]")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//p/a[text() = 'http://lingvodoc.ispras.ru']")))
    #add more verification points

def test_switch_to_new_version():
    #open the latest version
    WebDriverWait(config.driver, 5).until(EC.element_to_be_clickable((By.XPATH, "//p/a[text() = 'http://lingvodoc.ispras.ru']"))).click()
    #verify that we can see the latest version
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//b/a[text() = ' http://old.lingvodoc.at.ispras.ru']")))

#TBD: add more verification points
# use 'back' for switching to a new version
