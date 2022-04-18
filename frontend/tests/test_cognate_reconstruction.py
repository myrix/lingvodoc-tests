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


def test_cognate_reconst_compute():
    logout()
    login(admin,password)
    dictionary = 'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    Cognate_reconstruction = 'Cognate reconstruction'
    open_tools(Cognate_reconstruction)
    #click Compute button
    time.sleep(1)
    click_button_in_dialog('Compute')
    time.sleep(2) #do not remove
    waitForXpathDisappear("//div[contains(@class, 'visible active lingvo-modal2')]//button/span[contains(text(), 'Computing...')]", 1800)
    waitForXpath("//button[text() = 'Compute']", 50)
    time.sleep(3) #do not remove
    assert_equal(len(get_elements("//h3[contains(text(), 'Analysis results')]")), 1, "Analysis results should be found")
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 100)
    #verify РЕКОНСТРУКЦИЯ ПРАФОРМ
    text_to_verify = 'РЕКОНСТРУКЦИЯ ПРАФОРМ'
    waitForXpath("//h3[contains(text(), 'Analysis results')]/../div/pre[contains(text(), '" + text_to_verify + "')]", 180)

