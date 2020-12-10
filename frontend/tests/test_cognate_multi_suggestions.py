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


def test_lex_cognate_multisugg_udmurt_lang_orphans_on():
    logout()
    login(admin,password)
    dictionary = u'Dictionary of Komi-Yazva language'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_language_suggestions)
    WebDriverWait(config.driver, 25).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Add language')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(), 'Udmurt')]"))).click()
    time.sleep(1)
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #verify results
    text_to_verify = u'АВТОСООТВЕТСТВИЯ'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//pre[contains(text(), '" + text_to_verify + "')]")))

def test_lex_cognate_multisugg_udmurt_lang_orphans_off():
    # https://github.com/ispras/lingvodoc-react/issues/237
    #close previous dialog
    close_dialog()
    open_initial_page()
    dictionary = u'Dictionary of Komi-Yazva language'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_language_suggestions)
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Add language')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(), 'Udmurt')]"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'orphans')]"))).click()
    WebDriverWait(config.driver, COMPUTE_TIMEOUT). until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #verify results
    text_to_verify = u'Skipping text output, too long.'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//pre[contains(text(), '" + text_to_verify + "')]")))
    #close previous dialog
    close_dialog()


def test_lex_cognate_multisugg_acceptall():
    open_initial_page() #327
    time.sleep(2) #do not remove
    dictionary = u'Dictionary Upper Pelym dialect of Mansi language, author priest K.Slovcov,  1905' #u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, WORD_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_multi_language_suggestions)    
    WebDriverWait(config.driver, COMPUTE_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    element = WebDriverWait(config.driver, ANALYSIS_TIMEOUT).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]"))) #183
    scroll_to(element)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Connect all selected']")))
    scroll_to(element)
    element.click()
    time.sleep(1)
    #verify results
    text_to_verify = u'АВТОСООТВЕТСТВИЯ'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//pre[contains(text(), '" + text_to_verify + "')]")))
    #TBD: add more verification points found entries
    WebDriverWait(config.driver, 500).until(EC.invisibility_of_element_located((By.XPATH, "//div[@class = 'item' and contains(text(), '25')]"))) #25 connected
