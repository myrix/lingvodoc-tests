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

perspective_01 = 'Uralic › Mordovian › Erzya › Glossed text (based on the works of A. Doronin) › Glossed text by A. Doronin'
word_01 = 'эскелямс'

#https://github.com/ispras/lingvodoc-react/issues/692 #688 (all options on)

def test_select_perspective():
    open_tools_valency()
    create_valency_data(perspective_01)
    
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
    assert_equal(len(get_elements("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[4]//div[text()='Accepted by Норманская Юлия Викторовна']")), 1, "The order should change (second)")

def test_reject():
    #return to the initial state (reject it)
    waitForXpath("//div[@class = 'ui header' and text() = '" + word_01 + "']/../div[4]//button[text()='Reject']").click()
