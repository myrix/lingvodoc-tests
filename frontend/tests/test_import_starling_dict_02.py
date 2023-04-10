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

def set_field_type(column_name, field_type):
    waitForXpath("//button[text() = '" + column_name + "']/following-sibling::button[text()='Field Type']").click()
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(field_type)
    waitForXpath("//div[contains(@class, 'visible menu')]//span[text() = '" + field_type + "']").click()


# Testing https://github.com/ispras/lingvodoc-react/issues/700, #699
def test_import_starling_dict():
    def check_disabled_button(text_msg, text_btn='Next Step'):
        assert (get_element(f"//div[text() = '{text_msg}']") and
                not get_element(f"//button[text() = '{text_btn}']"))

    upload_file_in_my_file(file_01, 'Starling/CSV')
    #verify that file is uploaded
    my_file_search(file_01)
    time.sleep(2)
    #verify 1 match
    assert_equal(len(get_elements("//table/tbody/tr")), 1, "we should have only 1 match in the table")
    open_initial_page()
    submenu('Dashboard', 'Import Excel and Starling dictionaries')
    check_disabled_button('Please use at least one Starling column.')  #384
    waitForXpath("//div[@class = 'linker']//i[@class = 'dropdown icon']").click()
    waitForXpath("//div//span[text() = '" + file_01 + "']").click()
    check_disabled_button('Please use at least one Starling column.')  #384
    #keep all (5 elements) +verify the order #776
    waitForXpath("//div[@class = 'blob-columns']//button[1][text() = '" + word_01 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[2][text() = '" + word_02 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[3][text() = '" + word_03 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[4][text() = '" + word_04 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    waitForXpath("//div[@class = 'blob-columns']//button[5][text() = '" + word_05 + "']").click()
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    #click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    check_disabled_button('Please map all Starling columns to Lingvodoc types.')  #384
    #verify the order of buttons #776
    waitForXpath("//div[@class = 'blob-columns']/div[1]//button[text() = '" + word_01 + "']")
    waitForXpath("//div[@class = 'blob-columns']/div[2]//button[text() = '" + word_02 + "']")
    waitForXpath("//div[@class = 'blob-columns']/div[3]//button[text() = '" + word_03 + "']")
    waitForXpath("//div[@class = 'blob-columns']/div[4]//button[text() = '" + word_04 + "']")
    waitForXpath("//div[@class = 'blob-columns']/div[5]//button[text() = '" + word_05 + "']")
    #set Field types
    set_field_type(word_01, field_type_01 + ' (Text)')
    set_field_type(word_02, field_type_02 + ' (Text)')
    set_field_type(word_03, field_type_03 + ' (Text)')
    set_field_type(word_04, field_type_04 + ' (Text)')
    set_field_type(word_05, field_type_05 + ' (Text)')
    #click any column to make Next step visible
    waitForXpath("//button[text() = '" + word_01 + "']").click()
    #click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    # 384
    check_disabled_button(
        'Please select parent language and specify at least one translation for each Starling dictionary.',
        'Submit')
    ###
    #select parent language
    waitForXpath("//button[contains(@class, 'button') and text() = 'Select Parent Language']").click()
    waitForXpath("//span[text() = '" + parent_language + "']/../..//button[text() = 'Select']", 20).click()
    # 384
    check_disabled_button(
        'Please select parent language and specify at least one translation for each Starling dictionary.',
        'Submit')
    ###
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
    waitForXpath("//tbody//td[2]//span[contains(text(), '" + verify_01 + "')]")
    waitForXpath("//tbody//td[3]//span[contains(text(), '" + verify_02 + "')]")
    waitForXpath("//tbody//td[4]//span[contains(text(), '" + verify_03 + "')]")
    waitForXpath("//tbody//td[5]//span[contains(text(), '" + verify_04 + "')]")
    waitForXpath("//tbody//td[6]//span[contains(text(), '" + verify_05 + "')]")

def test_remove_uploaded_file():
    open_initial_page()
    open_my_files()
    waitForXpath("//table/thead/tr[1]/th/button[text() = '" + Browse + "']", 10)
    my_file_search(file_01)
    time.sleep(1)
    #click remove button
    waitForXpath("//table/tbody//a[contains(text(), '" + file_01 + "')]/../..//button[text() = 'Remove']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(@class,'ui green') and text()='Remove successful']")
    #verify 0 
    waitForXpathDisappear("//table/tbody//a[contains(text(), '" + file_01 + "')]")
    assert_equal(len(get_elements("//table/tbody//a[contains(text(), '" + file_01 + "')]")), 0, "we should have nothing in the table")

