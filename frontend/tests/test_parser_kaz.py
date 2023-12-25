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
perspective_name = 'Test_kaz_parser perspective' + date_stamp
dictionary_name = 'Test_kaz_parser' + date_stamp
file_to_upload = 'kaz.odt'
parser_name = 'Парсер казахского языка Apertium'
msg_in_task = '(2/2) Parsing of file kaz.odt finished'
parent_language = 'Altaic languages'

def test_create_dictionary():
    dashboard_create_dictionary_open()
    select_parent_language(parent_language)
    dictionary_name_and_metadata(dictionary_name)
    dictionary_markup_perspective_add(perspective_name)

def test_dictionary_open_created():
    waitForXpath("//a[text() = 'here']").click()
    time.sleep(1)
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']").click()
    # click '+'
    waitForXpath("//ul//i[contains(@class, 'lingvo-icon_plus')]/..").click()
    # and browse for a file 
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element(By.xpath("//ul//input"))
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #verify that file is loaded
    waitForXpath("//ul//button[contains(text(), '" + file_to_upload + "')]")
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
    #verify file parsed TBD: modify text after 528 is fixed
    waitForXpath("//div[text() = 'Parsing entity']/..//div[contains(text(), '" + msg_in_task + "')]", 60) #528
    #delete task
    waitForXpath("//div[text() = 'Parsing entity']/..//button[contains(@class, 'lingvo-task__delete')]", 15).click()
    time.sleep(1)
    #close tasks
    close_tasks_by_x()

word_01 = 'Кішкентай'
def test_text_markup_navigation():
    #https://github.com/ispras/lingvodoc-react/issues/507
    #refresh to see the table icon
    config.driver.refresh()
    time.sleep(1) # do not remove
    wait_for_successful_click("//button[text() = '" + parser_name + "']/following-sibling::button//i[contains(@class, 'lingvo-icon_table2')]",8)
    #click table icon to open text markup dialog
    #waitForXpath("//button[text() = '" + parser_name + "']/following-sibling::button//i[contains(@class, 'lingvo-icon_table2')]").click()
    #click the first word unverified
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '1' and @class = 'unverified' and text() = '" + word_01 + "']").click()
    #verify word becomes selected
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '1' and @class = 'unverified selected' and text() = '" + word_01 + "']")
    #Press Enter (Note: we are using Add variant interactive element)
    element = waitForXpath("//button[text()='Add variant']")
    element.send_keys(Keys.RETURN)
    #verify word is verified
    waitForXpath("//div[@id = 'markup-content']//p//span[@id = '1' and @class = 'verified' and text() = '" + word_01 + "']")
    #navigate back to the first word by arrow left button
    element.send_keys(Keys.ARROW_LEFT)
    #verify option is active for the first word
    waitForXpath("//span[text()='кішкентай']/preceding-sibling::div[contains(@class, 'checked fitted checkbox')]")
    element.send_keys(Keys.ARROW_RIGHT)
    element.send_keys("2")
    element.send_keys(Keys.ARROW_LEFT)
    #verify the second option is active for the second word
    waitForXpath("(//span[text()='қонақ үй'])[2]/preceding-sibling::div[contains(@class, 'checked fitted checkbox')]")
    ### 530
    waitForXpath("//button[text() = 'Add variant']").click()
    inputs = get_elements("//div[contains(@class, 'lingvo-modal2')]//input")
    for input in inputs:
        input.send_keys("1")
        input.send_keys(Keys.ARROW_RIGHT)  # 602
    waitForXpath("//button[text() = 'Create']").click()
    waitForXpath("//span[contains(@class, 'selected') and text() = 'қонақ үйге']")  # 602
    for _ in range(len(inputs)):
        element.send_keys(Keys.ARROW_RIGHT)
        first = get_element(
            "(//div[@class = 'item']//input[@type = 'checkbox'])[1]"
            ).is_selected()
        assert not first, "Navigation by words works not correct"
    ###

#https://github.com/ispras/lingvodoc-react/issues/531
def test_bottom_buttons():
    fixed_button = waitForXpath("//button[starts-with(text(), 'Remove from markup ')]")
    scroll_to_button = waitForXpath("//button[text() = 'Add variant']")
    modal = waitForXpath("//div[contains(@class, 'lingvo-modal2')]")
    waitForXpath("//span[text() = 'ойлайды']").click()
    bottom = modal.rect['y'] + modal.rect['height']
    assert fixed_button.rect['y'] + fixed_button.rect['height'] < bottom, "The buttons get out of the window edge"
    y1 = fixed_button.rect['y']
    scroll_to(scroll_to_button)
    y2 = fixed_button.rect['y']
    assert y1 == y2, 'Markup buttons must be fixed'

#https://github.com/ispras/lingvodoc-react/issues/511
def test_close_buttons():
    close_btns = get_elements("//i[@class = 'close icon']")
    assert len(close_btns) == 1, "Not one close button is on the page"

def test_close_markup_dialog():
    #click Close in markup dialog
    click_button_in_dialog("Close")
    #Click Ok in Confirmation dialog
    click_button_in_dialog("OK")

def test_delete_created_dictionary():
    # just to clean up
    delete_dictionary(dictionary_name)


