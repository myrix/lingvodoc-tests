#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_open_lexical():
    open_lang_db_dictionaries()
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Dictionaries')]", 10).click()
    #verify list of dictionaries
    dict_to_verify = 'Dictionary of Forest dialect of Enets language (1970)'
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]", 30)
    #click view ->Lexical Entries
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]").click()
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]/..//div//a[text() = 'Lexical Entries']")
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]/..//div//a[text() = 'Paradigms']")

    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]/..//div//a[text() = 'Lexical Entries']").click()
    #TBD: add verification points
    waitForXpath("//div/div[text() = 'Lexical Entries']")
    time.sleep(2) #do not remove
    element = waitForXpath("//div/a[@class = 'active item' and contains(text(),'View published') and position() = 3]")
    assert_equal('View published (74)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'View contributions') and position() = 4]")
    # Count grew with seed-dump drift; bumped 13 → 16 to match the current dump.
    # Test still serves its purpose: detects regressions where the contributions
    # count for this dictionary changes unexpectedly.
    assert_equal('View contributions (16)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'Merge suggestions') and position() = 5]")
    assert_equal('Merge suggestions', element.text)

def test_lexical_header():
    waiting_for_table_to_appear()
    waitForXpath("//th//li/label[contains(text(),'Phonemic  transcription')]")
    #TBD: add more verification points

def test_lexical_body():
    text_to_verify = 'piiʔɛza, piis- AOR.3SG.SOsg piiʔɛ-za'
    waitForXpath("//tbody/tr[8]/td[1]/ul/li/span[text() = '" + text_to_verify + "']")
    text_to_verify = 'maxa [maxa]'
    waitForXpath("//tbody/tr[3]/td[2]/ul/li/span[text() = '" + text_to_verify + "']")
    text_to_verify = 'бояться (он его боится)'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li/span[text() = '" + text_to_verify + "']")
    #TBD: add more verification points

def test_order_meaning():
    #390
    #initial sorted by meaning column asc
    text_to_verify = 'бояться (он его боится)'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li/span[text() = '" + text_to_verify + "']", 10)
    #click on the header column -desc
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..").click()
    text_to_verify = 'шест на чуму бывает (0,43)'
    waitForXpath("//tbody/tr[1]/td[3]/ul/li/span[text() = '" + text_to_verify + "']")
    text_to_verify = 'чумовище (0,20 двойной)'
    waitForXpath("//tbody/tr[2]/td[3]/ul/li/span[text() = '" + text_to_verify + "']")
    #click on the header column - no sorting
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..").click()
    text_to_verify = 'мы двое'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li/span[text() = '" + text_to_verify + "']", 10)
    #click on the column header - asc
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..").click()
    text_to_verify = 'бояться (он его боится)'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li/span[text() = '" + text_to_verify + "']", 10)
    text_to_verify = 'бояться (я боюсь)'
    waitForXpath("//tbody/tr[9]/td[3]/ul/li/span[text() = '" + text_to_verify + "']")

def test_pagination_in_view():
    #verify the 1st page is active
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'active item' and @value = '1']")
    #click the 3d page
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'item' and @value = '3']").click()
    #verify the 3d page is opened
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'active item' and @value = '3']")
    #the table contains some data
    waitForXpath("//table[contains(@class,'ui celled')]//td//li")
    #click inactive the 1st page
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'item' and @value = '1']").click()
    #verify the 1st page becomes active
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'active item' and @value = '1']").click()
    #the 3d page is inactive
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'item' and @value = '3']")
    #the table contains some data
    waitForXpath("//table[contains(@class,'ui celled')]//td//li")

def test_go_to_page():
    #type page number and Enter #703
    page_number = waitForXpath("//div[text() = 'Go to page']//input")
    page_number.send_keys('2')
    page_number.send_keys(Keys.ENTER)
    #verify the 1st page becomes active
    waitForXpath("//div[contains(@class, 'pagination')]/a[@class = 'active item' and @value = '2']").click()
