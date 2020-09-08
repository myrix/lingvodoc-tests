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
 
def test_lexical_save_dictionary_dialog():
    dictionary = u'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'" + dictionary + "')]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")))
    #open save dictionary dialog
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/div[5]/span[contains(text(),'Save dictionary')]")))
    element.click()
    header_text = u'Save \'Dictionary of Livvik dialect in Finland\'?'
    text_value = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Save')]"))).text
    assert_equal(header_text, text_value)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save all']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Close']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")))

def test_close_save_dialog():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()

#TBD: 
# save all, 
# verify generated file, 
# open generated file


 
