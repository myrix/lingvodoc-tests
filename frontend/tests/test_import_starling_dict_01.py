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

file_01 = 'Хантыйская базисная лексика.csv'
text_to_click = 'берёз.'
translation_to_enter = 'Autotest: 559'


# Testing https://github.com/ispras/lingvodoc-react/issues/559
def test_add_csv_file():
    upload_file_in_my_file(file_01, 'Starling/CSV')
    #verify that file is uploaded
    my_file_search(file_01)
    #verify 1 match
    assert_equal(len(get_elements("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def test_import_starling_dict():
    open_initial_page()
    submenu('Dashboard', 'Import Excel and Starling dictionaries')
    waitForXpath("//div[@class = 'linker']//i[@class = 'dropdown icon']").click()

    file_item_xpath = (
        "(//div[contains(@class, 'visible menu transition')]"
            "//div[@class = 'item']"
            "//span[text() = '" + file_01 + "'])[1]")
    scroll_to(wait_visible(file_item_xpath))
    wait_clickable_click(file_item_xpath)

    ##397
    waitForXpath("//div[text() = 'Please use at least one Starling column.']")
    ##

    waitForXpath("//div[@class = 'blob-columns']//button[text() = '" + text_to_click + "']").click()
    #select Keep
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    #click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()

    ##397
    waitForXpath("//div[text() = 'Please map all Starling columns to Lingvodoc types.']")
    ##

    #set Field type to Word
    waitForXpath("//button[text()='Field Type']").click()
    waitForXpath("//div[contains(@class, 'content popup-field-type')]//button[contains(@class, 'button') and text() = 'Word (Text)']").click()

    #click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()

    #select parent language (any)
    waitForXpath("//button[contains(@class, 'button') and text() = 'Select Parent Language']").click()
    waitForXpath("(//button[text()='Select'])[1]", 25).click()
    
    #type any name translation (any)
    input_element = waitForXpath("(//div[@class='ui input']//input)[1]")
    input_element.send_keys(translation_to_enter)
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Submit']").click()
    #open tasks and verify success
    click_tasks_button()
    waitForXpath("//div[text() = 'Starling dictionary conversion']/..//div[text() = '(10/10) Finished']", 60)
    
def test_starling_delete_task():
    #delete task
    waitForXpath("//div[text() = 'Starling dictionary conversion']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    close_tasks_by_x()

def test_remove_uploaded_file():
    open_initial_page()
    open_my_files()
    remove_uploaded_file(file_01)
    '''
    my_file_search(file_01)
    #click remove button
    waitForXpath("//table/tbody/tr[1]//button[text() = 'Remove']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    time.sleep(1) #do not remove
    '''
    #verify 0 
    assert_equal(len(get_elements("//table/tbody/tr")), 0, "we should have nothing in the table")


def test_dic_not_empty():
    # https://github.com/ispras/lingvodoc-react/issues/923
    my_csv = "nsamoyedmerged4.csv"
    column = "SOURCE"
    dictionary_name = "Autotest: 923"

    # upload csv file
    upload_file_in_my_file(my_csv, 'Starling/CSV')

    # import dictionary from my_file
    open_initial_page()
    submenu('Dashboard', 'Import Excel and Starling dictionaries')
    waitForXpath("//div[@class = 'linker']//i[@class = 'dropdown icon']").click()
    waitForXpath(f"//div//span[text() = '{my_csv}']").click()
    waitForXpath(f"//div[@class = 'blob-columns']//button[text() = '{column}']").click()
    # select Keep
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    # click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']", before=3).click()
    # set Field 'type' to Word
    waitForXpath("//button[contains(@class, 'button') and text() = 'Field Type']", before=3).click()
    waitForXpath(
        "//div[contains(@class, 'content popup-field-type')]//button[contains(@class, 'button') and text() = 'Word (Text)']").click()
    # click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    # select parent language (any)
    waitForXpath("//button[contains(@class, 'button') and text() = 'Select Parent Language']").click()
    waitForXpath("(//button[text()='Select'])[1]", 25).click()
    # type name translation
    waitForXpath("(//div[@class='ui input']//input)[1]").send_keys(dictionary_name)
    # open tasks
    click_tasks_button()
    # submit task and verify success
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Submit']").click()
    waitForXpath("(//div[text() = 'Starling dictionary conversion'])[1]/..//div[text() = '(10/10) Finished']", 90)
    waitForXpath("//button[not(contains(@class, 'disabled')) and text() = 'Clear completed']").click()

    # Check if the dictionary is not empty
    xpath_to_view = \
        f"//div[@class = 'divider text' and text() = '{dictionary_name}']/../../../..//span[text() = 'CSV (Starling) data']/../..//i[contains(@class, 'lingvo-icon_view')]"
    open_initial_page()
    open_dictionaries()
    #in My dictionaries tab
    refreshForXpathAppear(xpath_to_view).click()
    # Verify that the dictionary is not empty
    # here is just <dot> instead of text() because of multiply text nodes
    is_empty = get_element("//a[. = 'Publish (0)']")

    assert_is_none(is_empty)

    # remove my_file
    open_initial_page()
    open_my_files()
    remove_uploaded_file(my_csv)

    # remove my_dictionary(s)
    delete_dictionary(dictionary_name)

