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
ANALYSIS_TIMEOUT = 250
COMPUTE_TIMEOUT = 25

def test_cognate_multi_reconstr_disabled():
    logout()
    login(admin,password)
    dictionary = u'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    Cognate_multi_lang_reconstruction = u'Cognate multi-language reconstruction'
    open_tools(Cognate_multi_lang_reconstruction)
    #verify Compute button is disable
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//button[contains(@class, 'disabled')  and text() = 'Compute']")))
    #verify message
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Multiple languages required']")))

def test_cognate_multisugg_compute():
    #add language
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Add language')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(), 'Udmurt')]"))).click()
    time.sleep(1) #do not remove
    #click Compute button
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #verify РЕКОНСТРУКЦИЯ ПРАПРАФОРМ
    text_to_verify = u'РЕКОНСТРУКЦИЯ ПРАПРАФОРМ'
    WebDriverWait(config.driver, 180).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]/../div/pre[contains(text(), '" + text_to_verify + "')]")))

def test_remove_lang_disabled():
    #click [x] to remove language
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//h3[@class = 'ui header']//div[text() = 'Udmurt']/../../span/i[@class = 'delete icon']"))).click()
    time.sleep(1) #do not remove
    #verify Compute button is disable
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[contains(@class, 'disabled')  and text() = 'Compute']")))
    #verify message
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Multiple languages required']")))
