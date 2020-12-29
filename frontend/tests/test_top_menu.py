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

def test_signed_top_menu():
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Lingvodoc 3.0']")))
    #verify dashboard is not in top menu
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(@class, 'top_menu')]/div[text() = 'Dashboard']")), 0, "menu Dashboard should not be found")

#logout
def test_top_menu():
    logout()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Lingvodoc 3.0']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/span[text() = 'User']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Languages (English)']")))
    #TBD: add more verification points and position, verify that we do not have Dashboard

#TBD: add more tests for
# user_submenu
# tasks_submenu
# languages_submenu