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
perspective_name = 'Test_sah_parser perspective' + date_stamp
dictionary_name = 'Test_sah_parser' + date_stamp
file_to_upload = 'sah.odt'
parser_name = 'Парсер якутского языка Apertium (моноязыковой)'
msg_in_task = '(2/2) Parsing of file sah.odt finished'
parent_language = 'Altaic languages'
word_00 = 'баһылыырыттан'
lex_variant_00 = 'баһылаа'
word_01 = 'Саха'
lex_variant_01 = 'саха'
lex_variant_01_updated = lex_variant_01 + '_updated'
parts_variant_01 = 'parts_entered'
gr_variant_01 = 'N,nom,cop,aor,p3,sg'
gr_variant_01_updated = gr_variant_01 + '_updated1'
gross_variant_01 = 'gross_entered'
trans_ru_variant_01 = 'trans_ru_entered'

def enter_data(label, data):
    input_field = waitForXpath("//label[text() = '" + label + "']/..//input")
    input_field.clear()
    input_field.send_keys(data)

#https://github.com/ispras/lingvodoc-react/issues/595
#https://github.com/ispras/lingvodoc-react/issues/694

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
    input_element = config.driver.find_element(By.XPATH, "//ul//input")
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

def test_open_text_markup():
    #refresh to see the table icon
    config.driver.refresh()
    time.sleep(1) #do not remove
    #click table icon to open text markup dialog
    waitForXpath("//button[text() = '" + parser_name + "']/following-sibling::button//i[contains(@class, 'lingvo-icon_table2')]").click()
    #click word_00 #694
    waitForXpath("(//div[@id = 'markup-content']//p//span[@class = 'unverified' and text() = '" + word_00 + "'])[1]").click()
    #verify word becomes selected
    waitForXpath("(//div[@id = 'markup-content']//p//span[@class = 'unverified selected' and text() = '" + word_00 + "'])[1]")
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("(//span[text() = '" + lex_variant_00 + "'])")
    #verify initial gross
    assert_in('', waitForXpath("//span[text() = 'gloss: ']/..").text)
    #verify initial gr
    assert_in('V,tv,ger_aor,px3sg,abl', waitForXpath("//span[text() = 'gr: ']/..").text)
    #verify initial trans_ru
    assert_in('', waitForXpath("//span[text() = 'trans_ru: ']/..").text)
    

def test_text_markup_word_01():    
    #click word_01
    waitForXpath("(//div[@id = 'markup-content']//p//span[@class = 'unverified' and text() = '" + word_01 + "'])[1]").click()
    #verify word becomes selected
    waitForXpath("(//div[@id = 'markup-content']//p//span[@class = 'unverified selected' and text() = '" + word_01 + "'])[1]")
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    #verify proposed variant
    waitForXpath("(//span[text() = '" + lex_variant_01 + "'])[1]")
    #verify initial gross
    assert_in('', waitForXpath("//span[text() = 'gloss: ']/..").text)
    #verify initial gr
    assert_in('N,nom,cop,aor,p3,sg', waitForXpath("//span[text() = 'gr: ']/..").text)
    #verify initial trans_ru
    assert_in('', waitForXpath("//span[text() = 'trans_ru: ']/..").text)

def test_user_defined_variant_dialog():
    #open User defined variant dialog #596
    waitForXpath("(//i[@class='edit icon'])[1]").click()
    #verify dialog
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'header') and contains(text(), 'User defined variant')]")
    #in the opened dialog verify data
    waitForXpath("//div[contains(@class,'visible active')]//label[text() = 'Lex']/..//input")
    value = waitForXpath("//div[contains(@class,'visible active')]//label[text() = 'Lex']/..//input").get_attribute("value")
    assert_equal(lex_variant_01, value)
    value = waitForXpath("//div[contains(@class,'visible active')]//label[text() = 'Gr']/..//input").get_attribute("value")
    assert_equal(gr_variant_01, value)

def test_variant_edition():
    #in the opened dialog enter data
    value = waitForXpath("//div[contains(@class,'visible active')]//label[text() = 'Gr']/..//input").get_attribute("value")
    assert_equal(gr_variant_01, value)
    enter_data('Lex', lex_variant_01_updated)
    enter_data('Parts', parts_variant_01)
    enter_data('Gloss', gross_variant_01)
    enter_data('Gr', gr_variant_01_updated)
    enter_data('Trans_ru', trans_ru_variant_01)
    #click Save in User defined variant dialog
    waitForXpath("//div[text() = 'User defined variant']/..//div[contains(@class,'actions')]/button[text() = 'Save']").click()
    #verify lex modified
    waitForXpath("//div[@class = 'header']//span[text() = '" + lex_variant_01_updated + "']")
    #verify part
    assert_equal(parts_variant_01, waitForXpath("//div[@class = 'description']/span[text() = '" + parts_variant_01 + "']").text)
    #verify gross
    assert_equal('gloss: ' + gross_variant_01, waitForXpath("//span[text() = 'gloss: ']/..").text)
    #verify gr
    assert_equal('gr: ' + gr_variant_01_updated, waitForXpath("//span[text() = 'gr: ']/..").text)
    #verify trans_ru
    assert_equal('trans_ru: ' + trans_ru_variant_01, waitForXpath("//span[text() = 'trans_ru: ']/..").text)

def test_discard_markup():
    #click Close in markup dialog
    click_button_in_dialog("Close")
    #discard changes by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")

def test_save_markup():
    #click table icon to open text markup dialog
    waitForXpath("//button[text() = '" + parser_name + "']/following-sibling::button//i[contains(@class, 'lingvo-icon_table2')]").click()
    #click word_01
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '5' and @class = 'unverified' and text() = '" + word_01 + "']").click()
    #open User defined variant dialog
    waitForXpath("(//i[@class='edit icon'])[1]").click()
    value = waitForXpath("//div[contains(@class,'visible active')]//label[text() = 'Gr']/..//input").get_attribute("value")
    assert_equal(gr_variant_01, value)
    enter_data('Lex', lex_variant_01_updated)
    enter_data('Parts', parts_variant_01)
    enter_data('Gloss', gross_variant_01)
    enter_data('Gr', gr_variant_01_updated)
    enter_data('Trans_ru', trans_ru_variant_01)
    #click Save in User defined variant dialog
    waitForXpath("//div[text() = 'User defined variant']/..//div[contains(@class,'actions')]/button[text() = 'Save']").click()
    time.sleep(1)
    #click Save in markup dialog
    click_button_in_dialog("Save")
    #check that there is no error #611
    assert_xpath_absents("//div[starts-with(@class,'ui red')]", timeout=5)
    click_button_in_dialog("Close")
    #dialog should disapear
    assert_equal(len(get_elements("//div[contains(@class,'header') and contains(text(), 'Text markup')]")), 0, "Text markup dialog should disappear")

def test_delete_created_dictionary():
    # just to clean up
    delete_dictionary(dictionary_name)



