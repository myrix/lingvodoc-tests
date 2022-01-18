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

ANALYSIS_TIMEOUT = 300
COMPUTE_TIMEOUT = 25

def test_cognate_reconst_compute():
    logout()
    login(admin,password)
    dictionary = 'Dictionary of ABC for Moksha language (1892)'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    Cognate_reconstruction = 'Cognate reconstruction'
    open_tools(Cognate_reconstruction)
    #click Compute button
    waitForXpath("//button[text() = 'Compute']", COMPUTE_TIMEOUT).click()
    waitForXpath("//h3[contains(text(), 'Analysis results')]", ANALYSIS_TIMEOUT)
    #verify РЕКОНСТРУКЦИЯ ПРАФОРМ
    text_to_verify = 'РЕКОНСТРУКЦИЯ ПРАФОРМ'
    waitForXpath("//h3[contains(text(), 'Analysis results')]/../div/pre[contains(text(), '" + text_to_verify + "')]", 180)


