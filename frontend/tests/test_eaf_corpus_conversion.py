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

date_stamp = str(datetime.datetime.now())[-4:]
perspective_name = 'Test_eaf_perspective' + date_stamp
corpus_name = 'Test_eaf_parser' + date_stamp
file_to_upload = 'избранные_слова_из_Писания_Господа_ЮН_2.eaf'
dictionary_01 = 'Test_eaf_dictionary' + date_stamp


msg_in_task = ') Finished'
parent_language = 'Altaic languages'

#https://github.com/ispras/lingvodoc-react/issues/651
#https://github.com/ispras/lingvodoc-react/issues/649

def test_create_corpus_upload_file():
    dashboard_create_corpus_open()
    select_parent_language(parent_language)
    dictionary_name_and_metadata(corpus_name)
    corpus_perspective_add(perspective_name)
    #open
    waitForXpath("//a[text() = 'here']").click()
    time.sleep(1)
    #add entry
    waitForXpath("//button[text() = 'Add lexical entry']").click()
    # click '+'
    waitForXpath("//td[3]//i[contains(@class, 'lingvo-icon_plus')]/..").click()
    # and browse for a file 
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element(By.xpath("//ul//input"))
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #verify that file is loaded
    waitForXpath("//ul//a[contains(@href, '" + file_to_upload + "')]")

def test_eaf_convertion():
    #refresh to see the table icon
    config.driver.refresh()
    time.sleep(1)
    #click table icon to open text markup dialog
    waitForXpath("//td[3]//a[contains(@href, '" + file_to_upload + "')]/following-sibling::button//i[contains(@class, 'lingvo-icon_table2')]").click()
    #click Close in markup dialog
    click_button_in_dialog("Convert to dictionary...")
    time.sleep(1) #do not remove
    waitForXpath("//button[@class = 'rst__collapseButton']", 20)
    waitForXpath("//button[text() = 'Add']", 15).click()
    elt = waitForXpath("//div/input[@type = 'text']", 15)
    elt.clear()
    elt.send_keys(dictionary_01)
    waitForXpath("//button[text() = 'Select']", 15).click()
    waitForXpath("//button[text() = 'Convert']", 15).click()
    time.sleep(1) #do not remove
    click_button_in_dialog('Close')

def test_verify_task():
    #verify task view
    click_tasks_button()
    time.sleep(1) #do not remove
    #verify file parsed
    waitForXpath("//div[text() = 'Corpus conversion']/..//div[contains(text(), '" + msg_in_task + "')]", 500)
    #delete task
    waitForXpath("//div[text() = 'Corpus conversion']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)
    #close tasks
    close_tasks_by_x()

def test_delete_created_dictionary():
    # just to clean up
    delete_corpus(corpus_name)


