#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *

date_stamp = str(datetime.datetime.now())[-4:]
language_01 = 'Proto-Uralic'
parent_language = language_name_01 = 'Autotest language name' + date_stamp
dictionary_name = 'autotest toc dictionary' + date_stamp
perspective_name = 'autotest toc perspective' + date_stamp
"""
def test_open_dialict_classificat():
    submenu('Tools', 'Edit of the dialects classification')
    time.sleep(1) #do not remove    
    waitForXpath("//span[text() = 'Uralic']", 30)
    waitForXpath("//button[text() = 'Edit']", 15)
    waitForXpath("//button[text() = 'Create']", 15)
    #TBD: verify Add to TOC button is not available
    assert_equal(len(get_elements("//button[text() = 'Add to TOC']")), 0, "We should not have any Add to TOC buttons")
"""

#https://github.com/ispras/lingvodoc-react/issues/718
def test_create_language():
    logout()
    login(admin,password)
    submenu('Tools', 'Edit of the dialects classification')
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = '" + language_01 + "']/../../..//button[text() = 'Create']", 20).click()
    #Add translation in Create language dialog
    set_text("//div[contains(@class,'lingvo-gist-elem')]/input", language_name_01)
    waitForXpath("//div[contains(@class, 'visible active lingvo-modal2')]//button[text()='Add']").click()
    click_button_in_dialog('Save')
    time.sleep(1)
    #verify language is created
    waitForXpath("//div[text()='" + parent_language + "']")

def test_create_dictionary_in_lang():
    #add dictionary to the created language
    open_initial_page()
    dashboard_create_dictionary_open()
    #expand (Uralic->Proto-Uralic)
    waitForXpath("(//button[@class='rst__expandButton'])[1]").click()
    time.sleep(1)
    waitForXpath("(//button[@class='rst__expandButton'])[1]").click()
    time.sleep(1)
    waitForXpath("//span[text() = '" + parent_language + "']/../..//button[text() = 'Select']").click()
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that dictionary name and metadata is opened
    waitForXpath("//div[text() = 'Add one or more translations']")
    dictionary_name_and_metadata(dictionary_name)
    dictionary_markup_perspective_add(perspective_name)

def test_add_to_toc():
    open_initial_page()
    submenu('Tools', 'Edit of the dialects classification')
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = '" + parent_language + "']/../../..//button[text() = 'Add to TOC']", 20).click()

def test_verify_toc():
    #verify a new language appears in TOC
    open_initial_page()
    submenu(Language_databases, 'Dictionaries')
    waitForXpath("//li/button[contains(text(), '" + language_name_01 + "')]", 50).click()

def test_remove_from_toc():
    open_initial_page()
    submenu('Tools', 'Edit of the dialects classification')
    time.sleep(2) #do not remove
    waitForXpath("//div[text() = '" + parent_language + "']/../../..//button[text() = 'Remove from TOC']", 20).click()

def test_verify_no_toc():
    #verify a new language disappears from TOC
    open_initial_page()
    submenu(Language_databases, 'Dictionaries')
    refresh()
    assert_equal(len(get_elements("//li/button[contains(text(), '" + language_name_01 + "')]")), 0, "Language should not be in the TOC")

def test_delete_language():
    #delete dictionary to make it possible to delete language
    delete_dictionary(dictionary_name)
    #delete language
    open_initial_page()
    submenu('Tools', 'Edit of the dialects classification')
    time.sleep(1) #do not remove
    waitForXpath("//div[text()='" + parent_language + "']/../../..//button[text() = 'Delete']", 20).click()
    #verify language deleted
    open_initial_page()
    submenu('Tools', 'Edit of the dialects classification')
    time.sleep(2) #do not remove
    assert_equal(len(get_elements("//div[text()='" + parent_language + "']")), 0, "Language should be deleted")

#TBD: add more scenario Edit


