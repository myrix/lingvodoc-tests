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


def test_lex_cognate_sugg_unselect_match():
    logout()
    login(admin, password)
    open_initial_page()
    dictionary = 'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)    
    #deselect Match translations
    waitForXpath("//label[contains(text(), 'Match translations')]").click()
    wait_for_compute_results(1000, 50)
    """
    time.sleep(1)
    click_button_in_dialog('Compute')
    time.sleep(2) #do not remove
    waitForXpathDisappear("//div[contains(@class, 'visible active lingvo-modal2')]//button/span[contains(text(), 'Computing...')]", 1000)
    waitForXpath("//button[text() = 'Compute']", 50)
    """
    time.sleep(2) #do not remove
    assert_equal(len(get_elements("//h3[contains(text(), 'Analysis results')]")), 1, "Analysis results should be found") #571 #612
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 100)
    assert_equal(len(get_elements("//pre[text()='Skipping text output, too long.']")), 1, "too long text should be found")
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()
