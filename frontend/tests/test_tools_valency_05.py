#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from pytest import skip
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

perspective_01 = 'Uralic › Erzya › Glossed text by A. Doronin › Glossed text by A. Doronin'
word_01 = 'эскелямс'

#https://github.com/ispras/lingvodoc-react/issues/692 #688 (all options on)

def test_open_tools_valency():
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    config.driver.refresh() #workaround
    time.sleep(1)
    waitForXpath("//div[text() = 'Please select perspective.']", 60)

def test_select_perspective():
    waitForXpath("//div[text() = 'Please select perspective.']").click()
    time.sleep(1)
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(perspective_01, Keys.ENTER)

def test_sort_by_verbs():
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    #click a word
    waitForXpath("//div[text() = 'Verbs: ']//span[contains(text(), '" + word_01 + "')]").click()
    #TBD: verify this word is added in input
    #click Apply filter
    waitForXpath("//button[text() = 'Apply filter (prefix \"" + word_01 + "\")']").click()
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]").text
    assert_equal(text_to_verify, 'Instances (1-2/2):')

def test_accept():
    #Accept the 1st entry
    waitForXpath("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[3]//button[text()='Accept']").click()
    time.sleep(1)
    assert_equal(len(get_elements("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[3]//div[text()='Accepted by Норманская Юлия Викторовна']")), 1, "This is the first item")

def test_sort_by_cases():
    waitForXpath("//label[text()='Sort by cases']").click()
    time.sleep(1)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]").text
    assert_equal(text_to_verify, 'Instances (1-2/2):')
    #verify index is changed
    assert_equal(len(get_elements("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[4]//div[text()='Accepted by Норманская Юлия Викторовна']")), 1, "This is the first item")

def test_sort_by_acceptance():
    waitForXpath("//label[text()='Sort by acceptance']").click()
    time.sleep(1)
    #verify the order of items (the first)
    assert_equal(len(get_elements("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[4]//div[text()='Accepted by Норманская Юлия Викторовна']")), 1, "This is the first item")
    waitForXpath("//label[text()='Sort by acceptance (accepted first) ']")
    #click reorder
    waitForXpath("//i[contains(@class,'sync alternate')]").click()
    time.sleep(1)
    assert_equal(len(get_elements("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[5]//div[text()='Accepted by Норманская Юлия Викторовна']")), 1, "The order should change (second)")

def test_reject():
    #return to the initial state (reject it)
    waitForXpath("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[5]//button[text()='Reject']").click()
