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

def test_lex_cognate_multisugg_acceptall():
    dictionary = u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_language_suggestions)    
    WebDriverWait(config.driver, 25).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    element = WebDriverWait(config.driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    scroll_to(element)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Connect all selected']")))
    scroll_to(element)
    element.click()
    time.sleep(1)
    #TBD: add more verification points found entries


