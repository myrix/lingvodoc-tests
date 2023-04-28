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

perspective_to_add_01 = 'Uralic › Mansi › Eastern dialect › Dictionary of Yukonda dialect of Mansi (Published) › Lexical Entries (Published)'

def test_phonological_statistical_distance_572():
    # https://github.com/ispras/lingvodoc-react/issues/572
    config.driver.get(server_url + "/dictionary/1230/570/perspective/1230/571/view")
    time.sleep(8) #do not remove
    open_tools(Phonological_statistical_distance)
    # Waiting for the page to load
    waitForXpath("//div[text() = 'Add perspective']", 35)
    #add Uralic › Mansi › Eastern dialect › Dictionary of Yukonda dialect of Mansi (Published) › Lexical Entries (Published)" perspective
    element = waitForXpath("//input[@class = 'search']")
    element.send_keys(perspective_to_add_01, Keys.ENTER)
    #click Create
    waitForXpath("//button[text() = 'Create']", 15).click()
    # Check that there was a message about the successful completion of the operation
    waitForXpath("//div[text() = 'Phonological statistical distance comparison is being computed. Please check out tasks for details.']", 15)

def test_result_verification():
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = 'Phonological statistical distance computation']/..//div[text() = '(1/1) Finished']", 1000)
    waitForXpath("//div[@class = 'lingvo-task__link']/a[contains(text(), 'Phonological statistical distance (2 perspectives).xlsx')]")
    # Check that there was no error message in the operation
    assert_xpath_absents("//div[text() = 'Phonological statistical distance computation']/..//div[contains(text(), 'Finished. no results produced')]",
                       timeout=5,
                       assert_msg="Error message <no results produced> found!")
    
def test_static_distance_delete_task():
    #delete task
    waitForXpath("//div[text() = 'Phonological statistical distance computation']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
