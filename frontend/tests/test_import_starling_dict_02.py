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
import os
from config import *

parent_language = 'Uralic'
date_stamp = str(datetime.datetime.now())[-4:]
file_01 = 'Казымский хантыйский.csv'
word_01 = 'Слово'
word_02 = 'Значение'
word_03 = 'Слово'
word_04 = 'Перевод контекста'
word_05 = 'Контекст'
field_type_01 = 'Word'
field_type_02 = 'Meaning'
field_type_03 = '(Literary) Word'
field_type_04 = 'Translation of paradigmatic forms'
field_type_05 = 'Paradigmatic forms and contexts'
dictionary_name_en = 'Autotest:700' + date_stamp
search_01 = 'all'
verify_01 = '1 all'
verify_02 = 'весь, все'
verify_03 = 'χŏλĭjewa'
verify_04 = '1. Он срубил все деревья; 2. Он убил всех животных; 3. Все эти мужчины — братья'
verify_05 = '1. Λŭw jŭχλaλ χŏλĭjewa sewərsəλe ‘Он деревья все срубил’.'


def open_my_files():
    element = waitForXpath("//div[@class = 'right menu']/div", 10)
    element.click()
    waitForXpath("//a[text() = 'My files']").click()
    #TBD: remove this workaround #704
    config.driver.refresh()
    time.sleep(2)
    waitForXpath("//table/thead/tr[1]/th/button[text() = '" + Browse + "']", 10)

def add_csv_file(file_name):
    open_my_files()
    text_to_enter = '/files/' + file_01
    input_element = config.driver.find_element_by_xpath("//input[@id='file-select']") 
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #select Starling option
    waitForXpath("//table//div[contains(@class, 'basic button dropdown')]").click()
    waitForXpath("//table//div[contains(@class, 'visible menu transition')]//span[text() = 'Starling']").click()
    #click Upload
    waitForClickableXpath("//table/thead/tr[1]/th/button[text() = 'Upload']", 10).click()
    #verify that file is uploaded
    my_file_search(file_01)
    time.sleep(2)
    #verify 1 match
    assert_equal(len(get_elements("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def set_field_type(column_name, field_type):
    waitForXpath("//button[text() = '" + column_name + "']/following-sibling::button[text()='Field Type']").click()
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(field_type)
    waitForXpath("//div[contains(@class, 'visible menu')]//span[text() = '" + field_type + "']").click()


# Testing https://github.com/ispras/lingvodoc-react/issues/700, #699
def test_import_starling_dict():
    add_csv_file(file_01)
    open_initial_page()
    submenu('Dashboard', 'Import Excel and Starling dictionaries')
    waitForXpath("//div[@class = 'linker']//i[@class = 'dropdown icon']").click()
    waitForXpath("//div//span[text() = '" + file_01 + "']").click()
    #keep all (5 elements)
    waitForXpath("//div[@class = 'blob-columns']//button[text() = '" + word_01 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[text() = '" + word_02 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[3][text() = '" + word_03 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[text() = '" + word_04 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[text() = '" + word_05 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    #click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    #set Field types
    set_field_type(word_01, field_type_01)
    set_field_type(word_02, field_type_02)
    set_field_type(word_03, field_type_03)
    set_field_type(word_04, field_type_04)
    set_field_type(word_05, field_type_05)
    #click any column to make Next step visible
    waitForXpath("//button[text() = '" + word_01 + "']").click()
    #click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    #select parent language
    waitForXpath("//button[contains(@class, 'button') and text() = 'Select Parent Language']").click()
    waitForXpath("//span[text() = '" + parent_language + "']/../..//button[text() = 'Select']", 20).click()
    #fill in Translation for English  field
    set_text("(//div[@class='ui input']//input)[2]", dictionary_name_en)
    #submit
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Submit']").click()
    #open tasks and verify success
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = 'Starling dictionary conversion']/..//div[text() = '(10/10) Finished']", 25)

def test_starling_delete_task():
    #delete task
    waitForXpath("//div[text() = 'Starling dictionary conversion']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    close_tasks_by_x()

def test_columns_verification():
    open_initial_page()
    open_dictionaries()
    time.sleep(1)
    #Click View for our dictionary
    waitForXpath("//div[text() = '" + dictionary_name_en + "']/../../../../div[2]//a[contains(@href, '/edit')]").click()
    time.sleep(1)
    #verify header
    waitForXpath("//thead//th[2]//label[text() = '" + field_type_01 + "']")
    waitForXpath("//thead//th[3]//label[text() = '" + field_type_02 + "']")
    waitForXpath("//thead//th[4]//label[text() = '" + field_type_03 + "']")
    waitForXpath("//thead//th[5]//label[text() = '" + field_type_04 + "']")
    waitForXpath("//thead//th[6]//label[text() = '" + field_type_05 + "']")
    #verify table content
    search_for(search_01)
    waitForXpath("//tbody//td[2]//div[contains(text(), '" + verify_01 + "')]")
    waitForXpath("//tbody//td[3]//div[contains(text(), '" + verify_02 + "')]")
    waitForXpath("//tbody//td[4]//div[contains(text(), '" + verify_03 + "')]")
    waitForXpath("//tbody//td[5]//div[contains(text(), '" + verify_04 + "')]")
    waitForXpath("//tbody//td[6]//div[contains(text(), '" + verify_05 + "')]")

def test_remove_uploaded_file():
    open_initial_page()
    open_my_files()
    my_file_search(file_01)
    #click remove button
    waitForXpath("//table/tbody/tr[1]//button[text() = 'Remove']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    time.sleep(1) #do not remove
    #verify 0 
    assert_equal(len(get_elements("//table/tbody/tr")), 0, "we should have nothing in the table")

