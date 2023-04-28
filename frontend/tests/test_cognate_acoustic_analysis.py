#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

Cognate_acoustic_analysis = 'Cognate acoustic analysis'

def test_cognate_acoustic_analysis():
    # https://github.com/ispras/lingvodoc-react/issues/573
    config.driver.get(server_url + "/dictionary/657/3/perspective/657/4/view")
    time.sleep(5)
    open_tools(Cognate_acoustic_analysis)
    # Waiting for the page to load
    waitForXpath("//button[text() = 'Compute']", 15).click()
    # Check that there was a message
    waitForXpath("//div[text() = 'Cognate acoustic analysis is launched. Please check out tasks for details.']", 15)

def test_acoustic_delete_task():
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = '" + Cognate_acoustic_analysis + "']/..//div[text() = '(5/5) Finished']", 2000)
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), '.xlsx')]")
    # Check that there was no error message in the operation
    assert_xpath_absents("//div[text() = 'Cognate acoustic analysis']/..//div[contains(text(), '(1/1) Finished (ERROR)')]",
                       timeout=5,
                       assert_msg="Error message <(1/1) Finished (ERROR)> found!")

def test_delete_acoustic_task():
    #delete task
    waitForXpath("//div[text() = '" + Cognate_acoustic_analysis + "']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
