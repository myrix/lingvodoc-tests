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

perspective_01 = 'Uralic › Permian › Udmurt › Corpus of Udmurt texts (2021) › Texts'
word_01 = '1'
perspective_02 = 'Altaic languages › Turkic languages › Kazakh › Corpus of Kazakh text parser › Корпус казахский тест'
word_02 = 'аралас'

#https://github.com/ispras/lingvodoc-react/issues/762 (non-existent verb prefix filter)

def test_non_existing_verb_prefix():
    open_tools_valency()
    create_valency_data(perspective_01)
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    #type '1' in No verbs field
    set_text("//input[@placeholder = 'Verb prefix filter...']", word_01)
    #click Apply filter
    waitForXpath("//button[text() = 'Apply filter (prefix \"" + word_01 + "\")']").click()
    #verify
    waitForXpath("//p[text() = 'No instances.']")
    #TBD: option Sort by verbs OFF #783
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]").text
    assert_in('Instances (1-25', text_to_verify)

# https://github.com/ispras/lingvodoc-react/issues/686
def test_sort_by_verbs():
    open_initial_page()
    open_tools_valency()
    create_valency_data(perspective_01)
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    # type '1' in No verbs field
    set_text("//input[@placeholder = 'Verb prefix filter...']", word_01)
    # choose another perspective
    create_valency_data(perspective_02, init_text=perspective_01)
    waitForXpath("//label[text()='Sort by verbs']").click()
    # verify that input is not filled and set text
    set_text("//input[@placeholder = 'Verb prefix filter...' and @value= '']", word_01)
    # uncheck and check again 'Sort by verbs'
    waitForXpath("//label[text()='Sort by verbs']").click()
    waitForXpath("//label[text()='Sort by verbs']").click()
    # verify that input is not filled
    waitForXpath("//input[@placeholder = 'Verb prefix filter...' and @value= '']")
