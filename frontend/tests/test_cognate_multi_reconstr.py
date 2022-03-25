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

ANALYSIS_TIMEOUT = 350
COMPUTE_TIMEOUT = 25
# testing https://github.com/ispras/lingvodoc-react/issues/272
def test_cognate_multi_reconstr_disabled():
    logout()
    login(admin,password)
    dictionary = 'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    Cognate_multi_lang_reconstruction = 'Cognate multi-language reconstruction'
    open_tools(Cognate_multi_lang_reconstruction)
    #verify Compute button is disable
    waitForXpath("//button[contains(@class, 'disabled')  and text() = 'Compute']", 20)
    #verify message
    waitForXpath("//div[@class = 'header' and text() = 'Multiple languages required']")

def test_cognate_multi_options():
    #add language
    waitForXpath("//div[contains(text(), 'Add language')]", 20).click()
    waitForXpath("//span[contains(text(), 'Udmurt')]", 20).click()
    time.sleep(1) #do not remove
    #verify that Compute button is available #547
    waitForXpath("//button[@class = 'ui button lingvo-button-violet' and text() = 'Compute']", COMPUTE_TIMEOUT)
    #Make the first Select/deselect all language's dictionaries option - OFF (unchecked)
    waitForXpath("//span[contains(text(), 'Select/deselect all language')]/../div[contains(@class, 'checkbox')]").click()
    #verify that Compute button becomes disabled #568
    waitForXpath("//button[contains(@class, 'disabled') and text() = 'Compute']")
    #Make Select/deselect all dictionaries - ON (from '-' to 'checked')
    waitForXpath("//span[text() = 'Select/deselect all dictionaries']/../div[contains(@class, 'checkbox')]").click()
    #verify that Compute button becomes enabled
    waitForXpath("//button[@class = 'ui button lingvo-button-violet' and text() = 'Compute']")
    #Make Select/deselect all dictionaries - OFF (from 'checked' to 'unchecked')
    waitForXpath("//span[text() = 'Select/deselect all dictionaries']/../div[contains(@class, 'checkbox')]").click()
    #verify that Compute button becomes disabled
    waitForXpath("//button[contains(@class, 'disabled') and text() = 'Compute']")
    #Make Select/deselect all dictionaries - ON (from 'unchecked' to 'checked')
    waitForXpath("//span[text() = 'Select/deselect all dictionaries']/../div[contains(@class, 'checkbox')]").click()
    #verify that Compute button becomes enabled
    waitForXpath("//button[@class = 'ui button lingvo-button-violet' and text() = 'Compute']")

def test_cognate_multisugg_compute():
    #click Compute button
    waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    time.sleep(2) #do not remove
    waitForXpathDisappear("//div[contains(@class, 'visible active lingvo-modal2')]//button/span[contains(text(), 'Computing...')]", 1700)
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 600)
    #verify РЕКОНСТРУКЦИЯ ПРАПРАФОРМ
    text_to_verify = 'РЕКОНСТРУКЦИЯ ПРАПРАФОРМ'
    waitForXpath("//h3[contains(text(), 'Analysis results')]/../div/pre[contains(text(), '" + text_to_verify + "')]", 180)

def test_remove_lang_disabled():
    #click [x] to remove language
    waitForXpath("//h3[@class = 'ui header']//div[text() = 'Udmurt']/../../span/i[@class = 'delete icon']", 20).click()
    time.sleep(1) #do not remove
    #verify Compute button is disable
    waitForXpath("//button[contains(@class, 'disabled')  and text() = 'Compute']", 10)
    #verify message
    waitForXpath("//div[@class = 'header' and text() = 'Multiple languages required']")
