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
ANALYSIS_TIMEOUT = 80
COMPUTE_TIMEOUT = 25


def test_lex_cognate_multisugg_acceptall():
    dictionary = u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_language_suggestions)    
    WebDriverWait(config.driver, COMPUTE_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    element = WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    scroll_to(element)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Connect all selected']")))
    scroll_to(element)
    element.click()
    time.sleep(1)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()
    #TBD: add more verification points found entries


def test_lex_cognate_multisugg_udmurt_lang_orphans_off():

    # https://github.com/ispras/lingvodoc-react/issues/237
    open_initial_page()
    dictionary = u'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_language_suggestions)
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Add language')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(), 'Udmurt')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'orphans')]"))).click()
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
