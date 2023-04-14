#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

parent_language = 'Uralic'
date_stamp = str(datetime.datetime.now())[-4:]
dict_name_01 = "Test_dictionary_name" + date_stamp
dict_perspective_name_01 = "Test_perspective_name" + date_stamp

dict_01_renamed = dict_name_01 + '_renamed'
pers_01_renamed = dict_perspective_name_01 + '_renamed'

def test_dictionary_name_and_metadata():
    dashboard_create_dictionary_open()
    select_parent_language(parent_language)

    #add more translation click Add button
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(dict_name_01)

    #verify that Expedition is ON by default
    class_attr = waitForXpath("//label[text() = 'Expedition']/..").get_attribute("class")
    assert_in("ui checked radio checkbox", class_attr)
    #verify that Expedition is OFF by default
    class_attr = waitForXpath("//label[text() = 'Archive']/..").get_attribute("class")
    assert_in("ui radio checkbox", class_attr)
    #enter Authors
    input_field = waitForXpath("//label[text() = 'Authors']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Authors")
    input_field.send_keys(Keys.RETURN)
    #enter Interrogator
    input_field = waitForXpath("//label[text() = 'Interrogator']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Interrogator")
    input_field.send_keys(Keys.RETURN)
    #enter Informant
    input_field = waitForXpath("//label[text() = 'Informant']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Informant")
    input_field.send_keys(Keys.RETURN)
    #enter Human settlement
    input_field = waitForXpath("//label[text() = 'Human settlement']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Human settlement")
    input_field.send_keys(Keys.RETURN)
    #enter Years
    input_field = waitForXpath("//label[text() = 'Years']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Years")
    input_field.send_keys(Keys.RETURN)
    #enter Processing
    input_field = waitForXpath("//label[text() = 'Processing']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Processing")
    input_field.send_keys(Keys.RETURN)
    #enter Type of discourse
    input_field = waitForXpath("//label[text() = 'Type of discourse']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Type of discourse")
    input_field.send_keys(Keys.RETURN)
    #enter Type of speech
    input_field = waitForXpath("//label[text() = 'Type of speech']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Type of speech")
    input_field.send_keys(Keys.RETURN)
    #enter Speech genre
    input_field = waitForXpath("//label[text() = 'Speech genre']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_Speech genre")
    input_field.send_keys(Keys.RETURN)
    #enter The theme of the text
    input_field = waitForXpath("//label[text() = 'The theme of the text']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_The theme of the text")
    input_field.send_keys(Keys.RETURN)
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that add perspective is opened
    waitForXpath("//div[text() = 'Add one or more perspectives']")

def test_dictionary_perspective_add():
    #add perspective
    waitForXpath("//button[text() = 'Add perspective']").click()
    time.sleep(1)
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter perspective translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(dict_perspective_name_01)
    #verify Create appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Create']").click()
    time.sleep(1)
    #verify that dictionary created
    waitForXpath("//div[text() = 'Dictionary created']")

def test_dictionary_open_created():
    waitForXpath("//a[text() = 'here']").click()
    time.sleep(1)
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']")
    #TBD: add more verification points (names etc) Uralic - Test_translation - Test_perspective translation

#https://github.com/ispras/lingvodoc-react/issues/379
#https://github.com/ispras/lingvodoc-react/issues/825
def test_renaming():
    dd = "(//div[contains(@class, 'lingvo-dropdown-inline_perspective')])"
    pp = "//span[text() = 'Properties']"
    #input = "//div[text() = 'Russian (Русский)']/../preceding-sibling::input"
    #update = "//div[text() = 'Russian (Русский)']/../following-sibling::button"
    input = "//div[contains(@class, 'label-input-adaptive')]/input"
    update = "//div[contains(@class, 'label-input-adaptive')]/button"

    waitForXpath(f"{dd}[1]").click()
    waitForXpath(f"{dd}[1]{pp}").click()
    set_text(input, dict_01_renamed)
    waitForXpath(update).click()
    close_dialog_x()

    waitForXpath(f"{dd}[2]").click()
    waitForXpath(f"{dd}[2]{pp}").click()
    set_text(input, pers_01_renamed)
    waitForXpath(update).click()
    close_dialog_x()

    waitForXpath(f"//div[contains(@class, 'lingvo-dropdown-inline_perspective')]/div[text() = '{dict_01_renamed}']")
    waitForXpath(f"//div[contains(@class, 'lingvo-dropdown-inline_perspective')]/div[text() = '{pers_01_renamed}']")

def test_delete_created_dictionary():
    delete_dictionary(dict_01_renamed)

#TBD: 
# add more verification points
