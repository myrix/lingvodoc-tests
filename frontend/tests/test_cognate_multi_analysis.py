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

def test_cognate_multi_analysis_compute():
    logout()
    login(admin,password)
    dictionary = u'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    Cognate_multi_lang_analysis = u'Cognate multi-language analysis'
    open_tools(Cognate_multi_lang_analysis)
    #click Compute button
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #verify results
    text_to_verify = 'XLSX-exported analysis results'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), '" + text_to_verify + "')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Etymological distance tree:')]")))
    text_to_verify = u'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//pre[contains(text(), '" + text_to_verify + "')]")))
    #close dialog
    close_dialog()

def test_cognate_multi_udmurt_lang():
    open_initial_page()
    dictionary = u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_lang_analysis)
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Add language')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(), 'Udmurt')]"))).click()
    time.sleep(1) #do not remove 
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, 250).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    text_to_verify = 'XLSX-exported analysis results'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), '" + text_to_verify + "')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Etymological distance tree:')]")))
    text_to_verify = u'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//pre[contains(text(), '" + text_to_verify + "')]")))

