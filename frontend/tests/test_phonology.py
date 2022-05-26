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


def test_phonology():
    # https://github.com/ispras/lingvodoc-react/issues/451
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/2088/4/perspective/2088/7/view")
    time.sleep(5)
    open_tools(Phonology)
    time.sleep(1) #do not remove
    # Waiting for the page to load
    waitForXpath("//div[contains(@class, 'visible active')]/div[text() = 'Phonology']", 35)
    waitForXpath("//button[text() = 'Create']", 15).click()
    # Check that there was a message about the successful completion of the operation
    waitForXpath("//div[text() = 'Phonology is being compiled. Please check out tasks for details.']", 15)

def test_phonology_verify_results():
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = 'Phonology compilation']/..//div[text() = '(4/4) Finished']", 100)
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), '.xlsx')]")
    assert_equal(len(get_elements("//div[@class = 'lingvo-task__link']/a[contains(text(), '.png')]")), 0, "png should not be generated") #523
    # Check that there was no error message in the operation
    assert_xpath_found("//div[text() = 'Phonology compilation']/..//div[contains(text(), '(4/4) Finished, no result produced')]",
                       timeout=5,
                       assert_msg="Error message <(4/4) Finished, no result produced> found!")
    
def test_phonology_delete_task():
    #delete task
    waitForXpath("//div[text() = 'Phonology compilation']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)

#TBD:
#523 set threshold to 1 and verify the generated png 