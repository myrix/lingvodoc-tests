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
    time.sleep(1)
    click_button_in_dialog('Compute')
    time.sleep(2) #do not remove
    waitForXpath("//button[contains(@class, 'lingvo-button-violet') and text() = 'Compute']", 900)
    time.sleep(10) #do not remove (h3 appears after sometime Compute becomes available)
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 100) #571 #612
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()
