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

WORD_TIMEOUT = 15
ANALYSIS_TIMEOUT = 150
COMPUTE_TIMEOUT = 25

def test_cognate_reconst_compute():
    logout()
    login(admin,password)
    dictionary = u'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    Cognate_reconstruction = u'Cognate reconstruction'
    open_tools(Cognate_reconstruction)
    #click Compute button
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #verify РЕКОНСТРУКЦИЯ ПРАФОРМ
    text_to_verify = u'РЕКОНСТРУКЦИЯ ПРАФОРМ'
    WebDriverWait(config.driver, 180).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]/../div/pre[contains(text(), '" + text_to_verify + "')]")))


