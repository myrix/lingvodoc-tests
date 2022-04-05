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

perspective_01 = 'Uralic › Udmurt › Corpus of Udmurt texts › удмуртские тексты'
word_01 = 'азинтыны'

#https://github.com/ispras/lingvodoc-react/issues/650 (sort options)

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

def test_sort_by_acceptance():
    waitForXpath("//label[text()='Sort by acceptance']").click() #688
    time.sleep(1)
    #verify Accepted items appears
    waitForXpath("//div[contains(text(), 'Accepted by')]")
    waitForXpath("//label[text()='Sort by acceptance (accepted first) ']")
    #click reorder
    waitForXpath("//i[contains(@class,'sync alternate')]").click()
    #unselect option
    waitForXpath("//label[text()='Sort by acceptance (accepted last) ']").click()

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
    assert_equal(text_to_verify, 'Instances (1-1/1):')

def test_sort_by_cases():
    waitForXpath("//label[text()='Sort by cases']").click()
    time.sleep(1)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]").text
    assert_equal(text_to_verify, 'Instances (1-1/1):')

#TBD: Sort by acceptance + Sort by verbs