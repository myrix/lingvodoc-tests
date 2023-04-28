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

# unique new dictionary name
new_dictionary = generate_unique_name()
msg_in_task = '(8/8) Finished'

def test_convert_to_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/214
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/2866/5/perspective/2866/9/view")
    time.sleep(5)
    # wait for a table appearance
    waitForXpath("//th[contains(@class, 'entityHeader')]", 50)
    waitForXpath("//div/a[contains(text(),'View published')]", 50).click()

    waitForXpath("//i[contains(@class, 'lingvo-icon_table2')]").click()
    waitForXpath("//div[text() = 'literary translation']", 15)
    waitForXpath("//button[text() = 'Convert to dictionary...']", 15).click()
    waitForXpath("//button[@class = 'rst__collapseButton']", 15)
    elt = waitForXpath("//div/input[@type = 'text']", 15)
    elt.clear()
    elt.send_keys(new_dictionary)
    #waitForXpath("//button[text() = 'Add']", 15).click() #TBD uncomment when #791 is fixed
    waitForXpath("//button[text() = 'Select']", 15).click()
    waitForXpath("//button[text() = 'Convert']", 15).click()
    time.sleep(1) #do not remove
    click_button_in_dialog('Close')

def test_verify_task():
    #verify task view
    click_tasks_button()
    time.sleep(1) #do not remove
    #verify file parsed
    waitForXpath("//div[@class = 'progress' and text() = '100%']", 500)
    waitForXpath("//div[text() = 'Corpus conversion']/..//div[contains(text(), '" + msg_in_task + "')]", 50)
    #close tasks
    close_tasks_by_x()

def test_not_empty_word_and_transcription():
    # https://github.com/ispras/lingvodoc-react/issues/258
    # this test must be after adding a new dictionary: test_convert_to_dictionary()
    open_initial_page()
    open_lexical_view(new_dictionary) #791
    waitForXpath("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 20)
    waitForXpath("//a[starts-with(., 'Edit (')]", 15).click()
    # Waiting for the page to load
    waitForXpath("//tbody/tr[*]", 15)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[2]/ul/li[*]")),
                                          "The first row of the table contains an empty <Word> field!")
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[3]/ul/li[*]")),
                                          "The first row of the table contains an empty <Phonemic transcription> field!")

def test_properties_for_converted_dict():
    #https://github.com/ispras/lingvodoc-react/issues/786
    open_initial_page()
    submenu('Dashboard', 'Dictionaries')
    waitForXpath("//div[contains(@class, 'ui dropdown link item')]//div[text() = '" + new_dictionary + "']").click()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = '" + new_dictionary + "']/..//div[text() = 'Properties']", 5).click()
    #verify properties dialog opens
    verify_text = "Dictionary" + " '" + new_dictionary + "' " + "properties" #794
    header_text = waitForXpath("//div[contains(@class, 'visible active lingvo-modal2')]//div[@class = 'header' and contains(text(), '" + new_dictionary + "')]").text
    assert_equal(verify_text, header_text)

def test_remove_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/217
    close_dialog_x() #close the previous dialog
    open_initial_page()
    submenu('Dashboard', 'Dictionaries')
    waitForXpath("//div[contains(@class, 'ui dropdown link item')]//div[text() = '" + new_dictionary + "']").click()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = '" + new_dictionary + "']/..//div[text() = 'Remove dictionary']", 15).click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    waitForXpathDisappear("//div[contains(@class, 'dropdown')]/div[text() = '" + new_dictionary + "']", 20)
    # check that there is no error
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=5)

def delete_task():
    click_tasks_button()
    time.sleep(1) #do not remove
    #delete task
    waitForXpath("//div[text() = 'Corpus conversion']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)
    #close tasks
    close_tasks_by_x()
