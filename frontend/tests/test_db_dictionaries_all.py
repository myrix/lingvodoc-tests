#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_dictionaries_display_mode():
    #open dictionaries page
    open_lang_db_dictionaries()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//form/div/label[text() = 'Display mode']")))
    #Verify options
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form//div[text() = 'By Languages']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form//div[text() = 'By Grants']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form//div[text() = 'By Organizations']")))

def test_dictionaries_sorting():
    #Sort by Organizations #441
    #Selecting by Organizations
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form//div[text() = 'By Organizations']"))).click()
    #Verifying Display mode By Organization
    organization_to_verify = u'Институт языка, литературы и истории КарНЦ РАН'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'" + organization_to_verify + "')]")))
    #Selecting by Languages to run following tests
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form//div[text() = 'By Languages']"))).click()
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(text(),'" + organization_to_verify + "')]")), 0, "Organizations should be invisible")

def test_languages_list():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/h3[text() = 'Select language']")))
    #TBD: Verify 'Start typing language name
    #Verify list of languages (e.g.): Dolgan [3]
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//li/button[text() = 'Dolgan [3]']")))
    
def test_dictionaries_list():
    #verify list of dictionaries
    dict_to_verify = u'Škotowo dialect of Primorije Korø-mar language  - speaker: Witalij W. Lee, né 1947. recorded in 2017 by Paulina Lee in Habarowsk'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]")))

def test_navigation_to_dictionary():
    #click any language in the list, verify navigation
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/button[text() = 'Dolgan [3]']"))).click()
    #verify that dictionary is highlighted
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[contains(@class, 'highlighted')]/span[text() = 'Dolgan']")))
    #navigation - Up
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = 'Up']"))).click()
    #TBD: verify that Up is not visible(@class does not contain 'back-top-button_show')

def test_filter_language():
    #type language
    lang = u'De'
    lang_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input")))
    lang_field.clear()
    lang_field.send_keys(lang)
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[1][text() = 'Hor Udege']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[2][text() = 'Southern Udege']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[3][text() = 'Udeghe']")))
    #select it from the list
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[text() = 'Udeghe']")))
    ActionChains(config.driver).move_to_element(element).click().perform()
    #verify navigation
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[contains(@class, 'highlighted')]/span[text() = 'Udeghe']")))

#TBD: add more tests 
# click Lingvodoc 3.0  
#logout and test filter_language

