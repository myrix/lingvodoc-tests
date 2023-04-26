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


def test_phonology_572():
    # https://github.com/ispras/lingvodoc-react/issues/572
    config.driver.get(server_url + "/dictionary/1230/570/perspective/1230/571/view")
    time.sleep(8) #do not remove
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
    # The huge timeout in the next command is because it takes much time alone,
    # but the test before goes with 'Cognate acoustic analysis' command.
    # So the needed data is cached beforehand and the command below takes much less time.
    waitForXpath("//div[text() = 'Phonology compilation']/..//div[text() = '(4/4) Finished']", 300)
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), '.xlsx')]")
    
def test_phonology_delete_task():
    #delete task
    waitForXpath("//div[text() = 'Phonology compilation']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
 