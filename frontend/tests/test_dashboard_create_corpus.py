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
corpus_name_01 = "Test_corpus_translation" + date_stamp
corpus_perspective_name_01 = "Test_corpus perspective" + date_stamp

def test_dashboard_create_corpus_open():
    dashboard_create_corpus_open()

def test_select_parent_language():
    select_parent_language('Uralic')
    #verify that corpus name and metadata is opened
    waitForXpath("//div[text() = 'Fill metadata information']")

def test_corpus_name_and_metadata():
    #https://github.com/ispras/lingvodoc-react/issues/817
    #add more translation click Add button
    waitForXpath("//button[text() = 'Add']").click()
    #enter translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(corpus_name_01)
    
    #verify that Expedition is ON by default
    class_attr = waitForXpath("//label[text() = 'Expedition']/..").get_attribute("class")
    assert_in("ui checked radio checkbox", class_attr)
    #verify that Archive is OFF by default
    class_attr = waitForXpath("//label[text() = 'Archive']/..").get_attribute("class")
    assert_in("ui radio checkbox", class_attr)
    #enter Authors
    input_field = waitForXpath("//label[text() = 'Authors']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Authors")
    input_field.send_keys(Keys.RETURN)

    ### https://github.com/ispras/lingvodoc-react/issues/748
    waitForXpath("//div[text() = 'Parent language']", before=1).click()
    waitForXpath("//div[text() = 'Corpus names and metadata']", before=1).click()
    ###

    #workaround to get out of expanded menu
    waitForXpath("//label[text() = 'Authors']").click()
    
    #enter Human settlement
    input_field = waitForXpath("//label[text() = 'Human settlement']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Human settlement")
    input_field.send_keys(Keys.RETURN)
    
    #enter Years
    input_field = waitForXpath("//label[text() = 'Years']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Years")
    input_field.send_keys(Keys.RETURN)
    #Testing #351, #647

    #enter Title of the work
    input_field = waitForXpath("//label[text() = 'Title of the work']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Title of the work")
    input_field.send_keys(Keys.RETURN)
    ### 351
    assert_xpath_absents("//div[contains(@class, 'modal')]/div[text() = 'Select settlement']", 3)
    ###
    #enter Genre
    input_field = waitForXpath("//label[text() = 'Genre']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Genre")
    input_field.send_keys(Keys.RETURN)
    #enter Time of writing
    input_field = waitForXpath("//label[text() = 'Time of writing']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Time of writing")
    input_field.send_keys(Keys.RETURN)
    #enter Quantitative characteristic
    input_field = waitForXpath("//label[text() = 'Quantitative characteristic']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Quantitative characteristic")
    input_field.send_keys(Keys.RETURN)
    #enter Bibliographic data of the source
    input_field = waitForXpath("//label[text() = 'Bibliographic data of the source']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Bibliographic data of the source")
    input_field.send_keys(Keys.RETURN)
    #enter Translator
    input_field = waitForXpath("//label[text() = 'Translator']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Translator")
    input_field.send_keys(Keys.RETURN)
    #enter Bibliographic data of the translation
    input_field = waitForXpath("//label[text() = 'Bibliographic data of the translation']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Bibliographic data of the translation")
    input_field.send_keys(Keys.RETURN)

    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    #verify that add perspective is opened
    waitForXpath("//div[text() = 'Add one or more perspectives']")

def test_corpus_perspective_add():
    corpus_perspective_add(corpus_perspective_name_01)

def test_corpus_open_created():
    waitForXpath("//a[text() = 'here']").click()
    ### 233
    table = "//table[contains(@class, 'lingvo-perspective-table')]"
    waitForXpath(table + "/thead//label[text() = 'Sound']")
    waitForXpath(table + "/thead//label[text() = 'Markup']")
    waitForXpath(table + "/thead//label[text() = 'Comment']")
    ###
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']", 10)
    #TBD: add more verification points (names etc) Uralic - Test_translation - Test_perspective translation

#https://github.com/ispras/lingvodoc-react/issues/315
def test_check_metadata():
    dd = "(//div[contains(@class, 'lingvo-dropdown-inline_perspective')])[position() = (last() - 1)]"
    pp = "//span[text() = 'Properties']"
    waitForXpath(dd).click()
    waitForXpath(dd+pp).click()
    time.sleep(3)
    inputs = get_elements("//div[@class = 'ui segment']//input")
    not_empty = sum(bool(input.get_attribute('value')) for input in inputs)
    close_dialog_x()
    assert not_empty >= 8, "Some fields of metadata have lost values"

def test_delete_created_corpus():
    delete_corpus(corpus_name_01)

def test_linked_fields():
    #https://github.com/ispras/lingvodoc-react/issues/831
    config.driver.get(server_url + '/create_corpus')
    #refresh()
    select_parent_language('Uralic')
    dictionary_name_and_metadata(corpus_name_01)
    corpus_perspective_add(corpus_perspective_name_01, True)
    #store fields values
    field_xpath = "//div[text() = 'Fields']/..//div[@class = 'divider text']"
    field_value_1 = [field.text for field in get_elements(field_xpath)]
    #click the first 'has linked field' checkbox
    waitForXpath("//div[text() = 'Fields']/..//label[text() = 'has linked field']").click()
    field_value_2 = [field.text for field in get_elements(field_xpath)]
    print(field_value_1)
    print(field_value_2)
    assert_equal(field_value_1.sort(), field_value_2.sort(), 'Field has disappeared after unlinking')

def test_add_entity():
    #https://github.com/ispras/lingvodoc-react/issues/446
    logout()
    login(admin)
    input_text = date_stamp
    pers_url = "/dictionary/3619/96801/perspective/3619/96802/edit"
    cell_xpath = "//table/tbody/tr[1]/td[2]"
    config.driver.get(server_url + pers_url)
    waitForXpath(f"{cell_xpath}//i[contains(@class, 'lingvo-icon_plus')]", 40, before=2).click()
    waitForXpath(f"{cell_xpath}//input[@type = 'text']").send_keys(input_text)
    waitForXpath(f"{cell_xpath}//i[contains(@class, 'lingvo-icon_save2')]", before=2).click()
    waitForXpath(f"{cell_xpath}//span[text() = '{input_text}']", 20, before=2)

#TBD: 
# add more verification points
