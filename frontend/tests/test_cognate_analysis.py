#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time # pylint: disable=unused-import
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_lex_cognate_analysis_for_perspective_authors():
    dictionary = u'Dictionary of Izhma dialect of Komi-Zyrian language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    #open Tools menu
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    assert_equal(len(get_elements("//div[contains(text(), '"+ Cognate_analysis +"')]")), 1)


def test_no_compute_for_nonauthor():
    open_initial_page()
    logout()
    dictionary = u'Dictionary of Izhma dialect of Komi-Zyrian language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    #open Tools menu
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    #Verify that for nonauthors Cognate commands are not accessible #445
    assert_equal(len(get_elements("//div[contains(text(), '"+ Cognate_analysis +"')]")), 0, "Cognate command should not be found")

def test_lex_cognate_analysis():
    try_catch(try_lex_cognate_analysis)
def try_lex_cognate_analysis():
    open_initial_page()
    login(admin, password)
    dictionary = u'Dictionary of Komi-Zyrian language of P.S.Pallas, XVIII cent. form A. J. Sjögren' #u'Dictionary of Izhma dialect of Komi-Zyrian language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_analysis)    
    waitForXpath("//button[text() = 'Compute']", 25).click()
    WebDriverWait(config.driver, 100).until(EC.presence_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    text_to_verify = 'XLSX-exported analysis results'
    waitForXpath("//a[contains(text(), '" + text_to_verify + "')]")
    text_to_verify = u'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    waitForXpath("//pre[contains(text(), '" + text_to_verify + "')]")
    #TBD: add more verification points
