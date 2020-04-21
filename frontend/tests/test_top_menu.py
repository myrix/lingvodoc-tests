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
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]/div[text() = 'Dashboard']")))

#logout
def test_top_menu():
    logout()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Lingvodoc 3.0']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Maps']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'User']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Languages(English)']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = 'Help']")))
    #TBD: add more verification points and position, verify that we do not have Dashboard

def test_maps_submenu():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Maps']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Map']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Search']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Storage']")))
    #verify visibility
    cl = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Map']/.."))).get_attribute("class")
    assert_in("visible", cl)

def test_maps_submenu_visibility():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Info']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Authors']")))
    #verify that submenu (Map) from previous menu (Maps) is not visible
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(@class, 'visible')]/a[text() = 'Map']")), 0, "submenu Map from Maps should be invisible")

def test_info_submenu_version():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Version']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'visible version')]//p[text() = 'Backend:']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'visible version')]//p[text() = 'Frontend:']")))

#TBD: add more tests for
# info_submenu 
# user_submenu
# tasks_submenu
# languages_submenu