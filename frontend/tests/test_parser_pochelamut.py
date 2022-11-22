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
perspective_name = 'Test_mariyskiy_parser perspective' + date_stamp
dictionary_name = 'Test_mariyskiy_parser' + date_stamp
file_to_upload = 'pochelamut.docx'
parser_name = 'Парсер марийского лугового языка Т.Архангельского'
msg_in_task = '(2/2) Parsing of file pochelamut.docx finished'
parent_language = 'Altaic languages'


#Testing https://github.com/ispras/lingvodoc-react/issues/587

def test_create_dictionary():
    dashboard_create_dictionary_open()
    select_parent_language(parent_language)
    dictionary_name_and_metadata(dictionary_name)
    dictionary_markup_perspective_add(perspective_name)

def test_dictionary_open_created():
    #open the created dictionary by clicking on 'here' link
    waitForXpath("//a[text() = 'here']").click()
    time.sleep(1)
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']").click()
    # click '+'
    waitForXpath("//ul//i[contains(@class, 'lingvo-icon_plus')]/..").click()
    # and browse for a file 
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element_by_xpath("//ul//input") 
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #verify that file is loaded
    waitForXpath("//ul//a[contains(@href, '" + file_to_upload + "')]")
    #open Parser execution dialog
    waitForXpath("//ul//i[contains(@class, 'lingvo-icon_power')]/..").click()
    time.sleep(1)
    waitForXpath("//div[@class = 'header' and text() = 'Parser execution']")

    #select parser from dropdown menu
    waitForXpath("//div[text() = 'Select parser']").click()
    time.sleep(1)
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = '" + parser_name + "']").click()
    #click Execute
    click_button_in_dialog('Execute')
    #verify
    waitForXpath("//div[@class = 'content' and text() = 'Parser task has been started']")
    time.sleep(2)
    #close dialog
    click_button_in_dialog('Close')
    #verify task view
    click_tasks_button()
    time.sleep(1) #do not remove
    #verify file parsed
    waitForXpath("//div[text() = 'Parsing entity']/..//div[contains(text(), '" + msg_in_task + "')]", 500)
    #delete task
    waitForXpath("//div[text() = 'Parsing entity']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)
    #close tasks
    close_tasks_by_x()

word_01 = 'мастарна-влак'
def test_text_markup_word_01():
    #refresh to see the table icon
    config.driver.refresh()
    time.sleep(1)
    #click table icon to open text markup dialog
    waitForXpath("//button[text() = '" + parser_name + "']/following-sibling::button//i[contains(@class, 'lingvo-icon_table2')]").click()
    #click word_01
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'unverified' and text() = '" + word_01 + "']").click()
    #verify word becomes selected
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'unverified selected' and text() = '" + word_01 + "']")
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("//div[@class = 'header']//span[text() = 'мастар']") 
    
word_02_1 = 'Эр'
word_02_1_variant = 'эр'
word_02_2 = 'эрдене'
word_02_2_variant = 'эрдене'
def test_text_markup_word_02():
    #click word_02
    waitForXpath("(//div[@id = 'markup-content']//p//span[@class = 'unverified' and text() = '" + word_02_1 + "'])[1]").click()
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("//div[@class = 'header']//span[text() = '" + word_02_1_variant + "']")
    #verify word becomes selected
    waitForXpath("(//div[@id = 'markup-content']//p//span[@class = 'unverified' and text() = '" + word_02_2 + "'])[1]").click()
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("//div[@class = 'header']//span[text() = '" + word_02_2_variant + "']")

def test_close_markup_dialog():
    #click Close in markup dialog
    click_button_in_dialog("Close")

def test_delete_created_dictionary():
    # just to clean up
    delete_dictionary(dictionary_name)




