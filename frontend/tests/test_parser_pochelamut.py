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

date_stamp = str(datetime.datetime.now())
perspective_name = 'Test_mariyskiy_parser perspective' + date_stamp
dictionary_name = 'Test_mariyskiy_parser' + date_stamp
file_to_upload = 'pochelamut.docx'
parser_name = 'Парсер марийского лугового языка Т.Архангельского'
msg_in_task = '(2/2) Parsing of file pochelamut.docx finished'

#Testing https://github.com/ispras/lingvodoc-react/issues/587

def test_dashboard_create_dictionary_open():
    submenu('Dashboard', 'Create dictionary')
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(@class,'ui header') and text() = 'Please, select the parent language']", 30)

def test_select_parent_language():
    #verify languages loaded
    waitForXpath("//span[text() = 'Altaic languages']/../..//button[text() = 'Select']", 20).click()
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that dictionary name and metadata is opened
    waitForXpath("//div[text() = 'Add one or more translations']")

def test_dictionary_name_and_metadata():
    #add more translation click Add button
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(dictionary_name)
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that add perspective is opened
    waitForXpath("//div[text() = 'Add one or more perspectives']")

def test_dictionary_perspective_add():
    #add perspective
    waitForXpath("//button[text() = 'Add perspective']").click()
    time.sleep(1)
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter perspective translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(perspective_name)

    #add new column
    waitForXpath("//button[text() = 'Add new column']").click()
    #select markup
    waitForXpath("//div[text() = 'Fields']/following-sibling::div//div[@class = 'ui selection dropdown']").click()
    time.sleep(1)
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Markup']").click()
    #verify Create appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Create']").click()
    time.sleep(1)
    #verify that dictionary created
    waitForXpath("//div[text() = 'Dictionary created']")

def test_dictionary_open_created():
    waitForXpath("//a[text() = 'here']").click()
    time.sleep(1)
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']").click()
    # click '+'
    waitForXpath("//ul//i[@class = 'plus icon']/..").click()
    # and browse for a file 
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element_by_xpath("//ul//input") 
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #verify that file is loaded
    waitForXpath("//ul//a[contains(@href, '" + file_to_upload + "')]")
    #open Parser execution dialog
    waitForXpath("//ul//i[@class = 'power icon']/..").click()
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
    waitForXpath("//button[text() = '" + parser_name + "']/following-sibling::button//i[@class = 'table icon']").click()
    #click word_01
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '284' and @class = 'unverified' and text() = '" + word_01 + "']").click()
    #verify word becomes selected
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '284' and @class = 'unverified selected' and text() = '" + word_01 + "']")
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("//div[@class = 'header']//span[text() = 'мастар']") 
    
word_02_1 = 'эр'
word_02_2 = 'эрдене'
def test_text_markup_word_02():
    #click word_02
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '1201' and @class = 'unverified' and text() = '" + word_02_1 + "']").click()
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("//div[@class = 'header']//span[text() = '" + word_02_1 + "']")
    #verify word becomes selected
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '1204' and @class = 'unverified' and text() = '" + word_02_2 + "']").click()
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("//div[@class = 'header']//span[text() = '" + word_02_2 + "']")

def test_close_markup_dialog():
    #click Close in markup dialog
    click_button_in_dialog("Close")

def test_delete_created_dictionary():
    # just to clean up
    delete_dictionary(dictionary_name)




