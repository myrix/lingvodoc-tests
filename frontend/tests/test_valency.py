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


def test_valency():
    # https://github.com/ispras/lingvodoc-react/issues/575
    config.driver.get(server_url + "/dictionary/3648/5/perspective/3648/8/view")
    time.sleep(5)
    open_tools(Valency)
    time.sleep(1) #do not remove
    # Check that there was a message about the successful completion of the operation
    waitForXpath("//div[text() = 'Valency data is being compiled. Check out tasks for details.']", 15)

def test_valency_verify_results():
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = 'Valency']/..//div[text() = '(1/1) Finished']", 60)
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), 'corpus.json.zip')]")
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), 'sentences.json.zip')]")
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), 'arx.json.zip')]")
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), 'valencies.json.zip')]")
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), 'result.json.zip')]")

def test_clear_completed():
    waitForXpath("//button[text() = 'Clear completed']").click() #517
    assert_equal(
        len(get_elements("//div[text() = 'Valency']/..//div[text() = '(1/1) Finished']")), 0,
        "there should be no finished tasks")
