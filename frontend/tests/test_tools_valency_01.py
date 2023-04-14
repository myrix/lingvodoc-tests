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
word_01 = 'Сӥзьыл'

#https://github.com/ispras/lingvodoc-react/issues/650

def test_select_perspective():
    logout()
    login(admin, password)
    open_tools_valency()

    create_valency_data(perspective_01)
    #verify options
    waitForXpath("//label[text()='Selected by default: off']")
    waitForXpath("//label[text()='Sort by verbs']")
    waitForXpath("//label[text()='Sort by cases']")
    #verify disabled buttons
    waitForXpath("//button[contains(@class, 'disabled') and text()='Accept all selected']")
    waitForXpath("//button[contains(@class, 'disabled') and text()='Reject all selected']")

#https://github.com/ispras/lingvodoc-react/issues/671
def test_select_sort_by():
    sort = "(//label[starts-with(text(), 'Sort by')])"
    input = "/preceding-sibling::input"

    for n in 1, 2, 3:
        get_element(f"{sort}[{n}]").click()
        assert get_element(f"{sort}[{n}]{input}").is_selected()

    for n in 3, 2, 1:
        get_element(f"{sort}[{n}]").click()
        assert not get_element(f"{sort}[{n}]{input}").is_selected()

def test_hover_over():
    assert_equal(len(get_elements("//span[text() = '" + word_01 + "']")), 1, "there should be 1 item")
    #hover over the word and verify that parser data is displayed
    element = waitForXpath("//span[text() = '" + word_01 + "']")
    ActionChains(config.driver).move_to_element(element).perform()
    time.sleep(1)
    waitForXpath("//div[contains(text(), 'gloss')]")
    
def test_accept_reject_01():
    #Accept 1 entry
    waitForXpath("//span[text() = '" + word_01 + "']/../..//button[text()='Accept']").click()
    #verify message
    waitForXpath("//div[contains(@class,'ui green') and text()='Set valency annotation.']")
    waitForXpath("//span[text() = '" + word_01 + "']/../..//div[text()='Accepted by Администратор']")
    #Reject it
    waitForXpath("//span[text() = '" + word_01 + "']/../..//button[text()='Reject']").click()
    #verify message
    waitForXpath("//div[contains(@class,'ui green') and text()='Set valency annotation.']")

def test_accept_reject_all():
    waitForXpath("//label[text()='Selected by default: off']").click()
    time.sleep(1)
    waitForXpathDisappear("//button[contains(@class, 'disabled') and text()='Accept all selected']")
    waitForXpath("//button[text()='Accept all selected']").click()
    #verify message
    waitForXpath("//div[contains(@class,'ui green') and text()='Set valency annotation.']")
    waitForXpath("//span[text() = '" + word_01 + "']/../..//div[text()='Accepted by Администратор']")
    waitForXpathDisappear("//button[contains(@class, 'disabled') and text()='Reject all selected']")
    waitForXpath("//button[text()='Reject all selected']").click()
    #verify message
    waitForXpath("//div[contains(@class,'ui green') and text()='Set valency annotation.']")
    waitForXpath("//label[text()='Selected by default: on']").click()
    #verify disabled buttons
    waitForXpath("//button[contains(@class, 'disabled') and text()='Accept all selected']")
    waitForXpath("//button[contains(@class, 'disabled') and text()='Reject all selected']")

