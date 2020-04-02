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
 
def test_lexical_open_statistics():
    dictionary = u'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")))
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/div[4]/span[contains(text(),'statistics...')]")))
    element.click()
    header_text = u'\'Lexical Entries\' statistics'
    text_value = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'statistics')]"))).text
    assert_equal(header_text, text_value)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Show statistics']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")))

def test_lexical_close_statistics():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()


#TBD: click show statistic
#add more verification points


 
