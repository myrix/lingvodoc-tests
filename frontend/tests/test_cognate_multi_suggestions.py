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


ANALYSIS_TIMEOUT = 250
COMPUTE_TIMEOUT = 25


def test_lex_cognate_multisugg_udmurt_lang_orphans_on():
    logout()
    login(admin,password)
    dictionary = u'Dictionary of Komi-Yazva language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_multi_language_suggestions)
    waitForXpath("//div[contains(text(), 'Add language')]", 25).click()
    waitForXpath("//span[contains(text(), 'Udmurt')]", 20).click()
    time.sleep(1)
    waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    waitForXpath("//h3[contains(text(), 'Analysis results')]", ANALYSIS_TIMEOUT)
    #verify results
    text_to_verify = u'АВТОСООТВЕТСТВИЯ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")

def test_lex_cognate_multisugg_udmurt_lang_orphans_off():
    # https://github.com/ispras/lingvodoc-react/issues/237
    #close previous dialog
    close_dialog()
    open_initial_page()
    dictionary = u'Dictionary of Komi-Yazva language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_multi_language_suggestions)
    waitForXpath("//div[contains(text(), 'Add language')]", 20).click()
    waitForXpath("//span[contains(text(), 'Udmurt')]", 20).click()
    waitForXpath("//label[contains(text(), 'orphans')]", 20).click()
    waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    waitForXpath("//h3[contains(text(), 'Analysis results')]", ANALYSIS_TIMEOUT)
    #verify results
    text_to_verify = u'Skipping text output, too long.'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
    #close previous dialog
    close_dialog()


def test_lex_cognate_multisugg_acceptall():
    open_initial_page() #327
    time.sleep(2) #do not remove
    dictionary = u'Dictionary Upper Pelym dialect of Mansi language, author priest K.Slovcov,  1905' #u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_multi_language_suggestions)    
    waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    element = waitForXpath("//h3[contains(text(), 'Analysis results')]", ANALYSIS_TIMEOUT) #183
    scroll_to(element)
    element = waitForXpath("//button[text() = 'Connect all selected']")
    scroll_to(element)
    element.click()
    time.sleep(1)
    #verify results
    text_to_verify = u'АВТОСООТВЕТСТВИЯ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
    #TBD: add more verification points found entries
    WebDriverWait(config.driver, 500).until(EC.invisibility_of_element_located((By.XPATH, "//div[@class = 'item' and contains(text(), '25')]"))) #25 connected
