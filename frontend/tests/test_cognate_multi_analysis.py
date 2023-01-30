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
ANALYSIS_TIMEOUT = 2800
COMPUTE_TIMEOUT = 50


def test_cognate_multi_analysis_compute():
    # https://github.com/ispras/lingvodoc-react/issues/933
    logout()
    login(admin,password)
    dictionary = 'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    Cognate_multi_lang_analysis = 'Cognate multi-language analysis'
    open_tools(Cognate_multi_lang_analysis)
    wait_for_compute_results(ANALYSIS_TIMEOUT, COMPUTE_TIMEOUT)
    #verify results
    assert_equal(len(get_elements("//h3[contains(text(), 'Analysis results')]")), 1, "Analysis results should be found")
    text_to_verify = 'XLSX-exported analysis results'
    waitForXpath("//a[contains(text(), '" + text_to_verify + "')]")
    waitForXpath("//div[contains(text(), 'Etymological distance tree')]")
    text_to_verify = 'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
    #close dialog
    close_dialog_x()

def test_cognate_multi_udmurt_lang():
    raise SkipTest
    open_initial_page()
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_multi_lang_analysis)
    waitForXpath("//div[contains(text(), 'Add language')]", 20).click()
    waitForXpath("//span[contains(text(), 'Udmurt')]", 20).click()
    time.sleep(1) #do not remove
    wait_for_compute_results(ANALYSIS_TIMEOUT, COMPUTE_TIMEOUT)
    waitForXpath("//h3[contains(text(), 'Analysis results')]",600)
    text_to_verify = 'XLSX-exported analysis results'
    waitForXpath("//a[contains(text(), '" + text_to_verify + "')]")
    waitForXpath("//div[contains(text(), 'Etymological distance tree')]")
    text_to_verify = 'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
