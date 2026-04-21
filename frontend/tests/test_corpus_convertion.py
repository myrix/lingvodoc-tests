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

def test_corpus_convert():
    # https://github.com/ispras/lingvodoc-react/issues/785
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/4084/5404/perspective/4084/5407/view")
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
    
    waitForXpath("//button[text() = 'Select']", 15).click()
    #select options
    waitForXpath("//label[text()='Only entries of paradigmatic annotated forms.']", 15).click()
    waitForXpath("//label[text()='Only to entries lacking words and transcriptions.']", 15).click()
    waitForXpath("//label[text()='Convert additional markup.']", 15).click()

    ###
    # https://github.com/ispras/lingvodoc-react/issues/792
    only_entries = \
        "//label[text() = 'Merge lexical entries by meaning.']/../..//label[text() = 'Only entries of paradigmatic annotated forms.']"
    all_entries = \
        "//label[text() = 'Merge lexical entries by meaning.']/../..//label[text() = 'All entries.']"
    checked = \
        "/../../div[contains(@class, 'checked')]"

    if get_element(all_entries + checked):
        get_element(only_entries).click()
        waitForXpath(only_entries + checked, before=1)
        get_element(all_entries).click()
        waitForXpath(all_entries + checked, before=1)
    else:
        get_element(all_entries).click()
        waitForXpath(all_entries + checked, before=1)
        get_element(only_entries).click()
        waitForXpath(only_entries + checked, before=1)
    ###

    #verify
    waitForXpath("//label[text()='Ӱгет (стр. 3-9).eaf...']", 5)
    waitForXpath("//label[text()='Ӱгет (стр. 9-15).eaf...']", 5)
    waitForXpath("//label[text()='Ӱгет (стр. 15-22).eaf...']", 5)
    waitForXpath("//label[text()='Ӱгет (стр. 22-28).eaf...']", 5)
    waitForXpath("//label[text()='Ӱгет (стр. 28-35).eaf...']", 5)

    waitForXpath("//button[text() = 'Convert' and not(contains(@class, 'disabled'))]", 15).click()
    time.sleep(1) #do not remove
    click_button_in_dialog('Close')

#https://github.com/ispras/lingvodoc-react/issues/232
def tests_convert_sound_markup():
    config.driver.get(server_url + "/dictionary/3021/71/perspective/3021/75/edit")
    # wait for a table appearance
    waitForXpath("//th[contains(@class, 'entityHeader')]", 50, before=5)
    waitForXpath("//i[contains(@class, 'lingvo-icon_table2')]").click()
    waitForXpath("//div[text() = 'literary translation']", 15)
    waitForXpath("//button[text() = 'Convert to dictionary...']", 15).click()
    waitForXpath("//button[@class = 'rst__collapseButton']", 15)
    elt = waitForXpath("//div/input[@type = 'text']", 15)
    elt.clear()
    elt.send_keys(new_dictionary)
    waitForXpath("//button[text() = 'Select']", 15).click()
    waitForXpath("//button[text() = 'Convert' and not(contains(@class, 'disabled'))]", 15).click()
    time.sleep(5)
    click_button_in_dialog('Close')

def test_verify_task():
    #verify task view
    click_tasks_button()
    time.sleep(1) #do not remove
    #verify file parsed
    waitForXpath("//div[@class = 'progress' and text() = '100%']", 500)
    # Waiting exactly for our task to finish.
    waitForXpath(
        "//div[text() = 'Corpus conversion']/..//div[contains(text(), '" + new_dictionary + "')]"
        "/following-sibling::div[contains(text(), '" + msg_in_task + "')]",
        50)
    #delete task
    waitForXpath("//div[text() = 'Corpus conversion']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)
    #close tasks
    close_tasks_by_x()

def test_dictionary_update():
    waitForXpath("//i[contains(@class, 'lingvo-icon_table2')]").click()
    waitForXpath("//div[text() = 'literary translation']", 15)
    waitForXpath("//button[text() = 'Convert to dictionary...']", 15).click()
    #select option
    waitForXpath("//label[text()='Update dictionary']").click()
    #select the previous created dictionary
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(new_dictionary, Keys.ENTER)
    waitForXpathDisappear("//button[contains(@class, 'disabled') and text() = 'Convert']")
    waitForXpath("//button[text() = 'Convert']").click()
    time.sleep(1) #do not remove
    click_button_in_dialog('Close')

def test_update_task():
    #verify task view
    click_tasks_button()
    time.sleep(1) #do not remove
    #verify file parsed
    waitForXpath("//div[@class = 'progress' and text() = '100%']", 500)
    # Waiting exactly for our task to finish.
    waitForXpath(
        "//div[text() = 'Corpus conversion']/..//div[contains(text(), '" + new_dictionary + "')]"
        "/following-sibling::div[contains(text(), '" + msg_in_task + "')]",
        50)
    #delete task
    waitForXpath("//div[text() = 'Corpus conversion']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)
    #close tasks
    close_tasks_by_x()

def test_remove_corpus():
    delete_dictionary(new_dictionary) #799

#TBD:Update
