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
perspective_name = 'Test_kaz_parser perspective' + date_stamp
dictionary_name = 'Test_kaz_parser' + date_stamp
file_to_upload = 'kaz.odt'
parent_language = 'Altaic languages'

def test_create_open_dictionary():
    logout()
    login(admin, password)
    time.sleep(5)
    dashboard_create_dictionary_open()
    select_parent_language(parent_language)
    dictionary_name_and_metadata(dictionary_name)
    dictionary_markup_perspective_add(perspective_name)
    waitForXpath("//a[text() = 'here']").click()
    time.sleep(1)
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']").click()
    # click '+'
    waitForXpath("//ul//i[contains(@class, 'lingvo-icon_plus')]/..").click()
    # and browse for a file 
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element(By.XPATH, "//ul//input")
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #verify that file is loaded
    waitForXpath("//ul//button[contains(text(), '" + file_to_upload + "')]")

def test_published_entry():
    #refresh to see the table icon
    config.driver.refresh()
    time.sleep(5)
    waitForXpath("//a[contains(@href, '/publish')]").click()
    waitForXpath("//button[contains(@class, 'disabled button lingvo-button-green lingvo-perspective-button') and text() = 'Publish Entities']")

def test_publish_entry():
    # https://github.com/ispras/lingvodoc-react/issues/142
    #deactivate checkbox
    waitForXpath("//a[contains(@href, '" + file_to_upload + "')]/../following-sibling::div").click()
    time.sleep(1)
    # wait button appear
    waitForXpath("//button[contains(@class, 'button lingvo-button-green lingvo-perspective-button') and text() = 'Publish Entities']", 10)
    #verify Publish(1)
    assert_equal(len(get_elements("//a[@class = 'active item' and contains(@href, '/publish')]")), 1, "we should have only 1 entry in the table")
    text_to_verify = waitForXpath("//a[contains(text(),'Publish')]").text
    safe_assert_equal(text_to_verify, 'Publish (1)')
    #verify View Published(0)
    text_to_verify = waitForXpath("//a[contains(text(),'View published')]").text
    safe_assert_equal(text_to_verify, 'View published (0)')

    #activate checkbox
    waitForXpath("//a[contains(@href, '" + file_to_upload + "')]/../following-sibling::div").click()
    time.sleep(1)
    #verify button becomes disabled
    waitForXpath("//button[contains(@class, 'disabled button lingvo-button-green lingvo-perspective-button') and text() = 'Publish Entities']")
    text_to_verify = waitForXpath("//a[contains(text(),'Publish')]").text
    safe_assert_equal(text_to_verify, 'Publish (1)')
    #verify View Published(1)
    text_to_verify = waitForXpath("//a[contains(text(),'View published')]").text
    safe_assert_equal(text_to_verify, 'View published (1)')

def test_unpublish_entry():
    #deactivate checkbox
    waitForXpath("//a[contains(@href, '" + file_to_upload + "')]/../following-sibling::div").click()
    time.sleep(1)
    #verify button becomes enabled
    waitForXpath("//button[contains(@class, 'button lingvo-button-green lingvo-perspective-button') and text() = 'Publish Entities']")
    text_to_verify = waitForXpath("//a[contains(text(),'Publish')]").text
    safe_assert_equal(text_to_verify, 'Publish (1)')
    #verify View Published(0)
    text_to_verify = waitForXpath("//a[contains(text(),'View published')]").text
    safe_assert_equal(text_to_verify, 'View published (0)')

def test_delete_created_dictionary():
    # just to clean up
    delete_dictionary(dictionary_name)

#https://github.com/ispras/lingvodoc-react/issues/689
def test_cell_checkboxes():
    dictionary = "/dictionary/4839/1/perspective/4839/2/publish"
    total = "//div[starts-with(text(), 'Total items:')]"
    cdriver().get(server_url + dictionary)
    waitForXpath(total, 15)
    waitForXpath(
        "//thead/tr/th[2]//div[contains(@class, 'checkbox')]").click()
    waitForXpath(
        "//thead/tr/th[3]//i[contains(@class, 'lingvo-icon_sort_up')]",
        before=2).click()
    checked = get_element(
        "//thead/tr/th[3]//input[@type = 'checkbox']"
        ).is_selected()
    assert not checked, "Checkbox(es) are checked spontaneously"

#https://github.com/ispras/lingvodoc-react/issues/150
def test_unauthorized_open_dictionary():
    dictionary = "/dictionary/2774/31/perspective/2774/35/publish"
    total = "//div[starts-with(text(), 'Total items:')]"
    cdriver().get(server_url + dictionary)
    waitForXpath(total, 15)
    logout()
    cdriver().get(server_url + dictionary)
    time.sleep(2)
    assert_xpath_absents(total, "The content must not be shown for unauthorized users")
