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

def test_open_my_files():
    element = waitForXpath("//div[@class = 'right menu']/div", 10)
    element.click()
    waitForXpath("//a[text() = 'My files']").click()

def test_browse():
    waitForXpath("//table/thead/tr[1]/th/button[text() = '" + Browse + "']", 10)
    waitForXpath("//table/thead/tr[1]/th/div[2]/div[text() = 'PDF']")
    waitForXpath("//table/thead/tr[1]/th/button[text() = '" + Upload +"']")

def test_header():
    waitForXpath("//table/thead/tr[2]/th[1][text() = 'Name']")
    waitForXpath("//table/thead/tr[2]/th[2][text() = 'Type']")
    waitForXpath("//table/thead/tr[2]/th[3][text() = 'Created']")
    waitForXpath("//table/thead/tr[2]/th[4][text() = 'Actions']")

def test_search():
    search_string = 'Социолингвистическая информация о нарымском диалекте селькупского языка.pdf'
    search_input = waitForXpath("//input[@placeholder = '" + Search + "']")
    search_input.clear()
    search_input.send_keys(search_string)
    #verify 1 match
    waitForXpath("//table/tbody/tr/td/a[text() = '" + search_string + "']")
    assert_equal(len(get_elements("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def test_add_csv_file():
    #verify that button Upload is disabled
    cl = waitForXpath("//table/thead/tr[1]/th/button[text() = 'Upload']").get_attribute("class")
    assert_in("disabled", cl)
    #verify Browse button
    waitForXpath("//table/thead/tr[1]/th/button[text() = 'Browse...']")
    
    file_to_upload = 'ненецкий 1.csv'
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element(By.XPATH, "//input[@id='file-select']")
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #select Starling option
    waitForXpath("//table//div[contains(@class, 'basic button dropdown')]").click()
    waitForXpath("//table//div[contains(@class, 'visible menu transition')]//span[text() = 'Starling/CSV']").click()
    #click Upload
    waitForXpath("//table/thead/tr[1]/th/button[text() = 'Upload']", 10).click()
    #verify that file is uploaded
    my_file_search(file_to_upload)
    #verify 1 match
    assert_equal(len(get_elements("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def test_remove_uploaded_file():
    #click remove button
    a_text = wait_visible("//table/tbody/tr[1]//a").text
    waitForXpath("//table/tbody/tr[1]//button[text() = 'Remove']").click()
    click_button_in_dialog("OK")
    waitForXpath("//div[contains(@class,'ui green') and text()='Remove successful']")
    #verify 0 
    waitForXpathDisappear(f"//table/tbody//a[text() = '{a_text}']")
    assert_equal(len(get_elements("//table/tbody/tr")), 0, "we should have nothing in the table")

#https://github.com/ispras/lingvodoc-react/issues/195
def test_open_uploaded_file():
    upload_file_in_my_file('english_txt.txt', 'PDF')
    refresh()
    waitForXpath("//a[text() = 'english_txt.txt']").click()
    waitForXpath("//pre[text() = 'This is txt file.']")

#TBD: verify content of the table, 
# Ordering
# open Import starlink 
# close dialog
# 381 -  import of Excel-exported CSVs in 'Import Starling dictionaries'



