#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *

WORD_TIMEOUT = 15
ANALYSIS_TIMEOUT = 2000
COMPUTE_TIMEOUT = 25

def test_cognate_multi_analysis_compute():
    logout()
    login(admin,password)
    dictionary = 'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    Cognate_multi_lang_analysis = 'Cognate multi-language analysis'
    open_tools(Cognate_multi_lang_analysis)
    #click Compute button
    waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT)
    time.sleep(1)
    waitForXpath( "//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    time.sleep(2) #do not remove
    waitForXpathDisappear("//div[contains(@class, 'visible active lingvo-modal2')]//button/span[contains(text(), 'Computing...')]", ANALYSIS_TIMEOUT)
    waitForXpath("//button[text() = 'Compute']", 50)
    time.sleep(3) #do not remove
    #waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    #waitForXpath("//h3[contains(text(), 'Analysis results')]", ANALYSIS_TIMEOUT)
    #verify results
    assert_equal(len(get_elements("//h3[contains(text(), 'Analysis results')]")), 1, "Analysis results should be found")
    text_to_verify = 'XLSX-exported analysis results'
    waitForXpath("//a[contains(text(), '" + text_to_verify + "')]")
    waitForXpath("//div[contains(text(), 'Etymological distance tree:')]")
    text_to_verify = 'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
    #close dialog
    close_dialog_x()

def test_cognate_multi_udmurt_lang():
    open_initial_page()
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_multi_lang_analysis)
    waitForXpath("//div[contains(text(), 'Add language')]", 20).click()
    waitForXpath("//span[contains(text(), 'Udmurt')]", 20).click()
    time.sleep(1) #do not remove 
    waitForXpath( "//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    time.sleep(2) #do not remove
    waitForXpathDisappear("//div[contains(@class, 'visible active lingvo-modal2')]//button/span[contains(text(), 'Computing...')]", 1700)
    time.sleep(2) # do not remove
    waitForXpath("//h3[contains(text(), 'Analysis results')]",600)
    text_to_verify = 'XLSX-exported analysis results'
    waitForXpath("//a[contains(text(), '" + text_to_verify + "')]")
    waitForXpath("//div[contains(text(), 'Etymological distance tree:')]")
    text_to_verify = 'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
