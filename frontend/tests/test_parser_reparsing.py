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


parser_name = 'Парсер коми-зырянского языка Т.Архангельского'
msg_in_task = '(2/2) Reparsing of file Куратова Вӧр гормӧг.odt finished'
href_01 = 'Куратова Вӧр гормӧг.odt'

word_01 = 'овнытӧ' #db has been changed red -> green
word_02 = 'корсьлы' #green


def enter_data(label, data):
    input_field = waitForXpath("//label[text() = '" + label + "']/..//input")
    input_field.clear()
    input_field.send_keys(data)

#Testing https://github.com/ispras/lingvodoc-react/issues/620

def test_open_komi_corpus():
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/3428/6/perspective/3428/9/edit")
    time.sleep(8) #do not remove
    #verify odt file is present
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[@class = 'table icon']")

def test_remove_from_markup():
    #click table icon to open text markup dialog
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[@class = 'table icon']").click()
    time.sleep(1)
    #word is unverified
    #waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified' and text() = '" + word_01 + "']")
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified' and text() = '" + word_02 + "']")
    #click word_01
    waitForXpath("//div[@id = 'markup-content']//p//span[text() = '" + word_01 + "']").click()
    #verify word becomes selected
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified selected' and text() = '" + word_01 + "']")
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    waitForXpath("//div[@class='actions']//button[contains(text(), 'Remove from markup')]").click()
    time.sleep(1)
    #confirm removing from markup by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    time.sleep(1)
    assert_equal(len(get_elements("//div[@id = 'markup-content']//p//span[@class = 'verified selected' and text() = '" + word_01 + "']")), 0, "Word should be not be selected")
    #click Save in markup dialog
    click_button_in_dialog("Save")
    time.sleep(3) #do not remove
    #click Close in markup dialog
    click_button_in_dialog("Close")
    time.sleep(2) #do not remove
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[@class = 'sync alternate icon']")

def test_redo_parser_execution():
    #reparsing
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[@class = 'sync alternate icon']").click()
    click_button_in_dialog("OK")
    #open tasks and verify reparsing file completed
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[@class='pushable']//div[text() = '" + msg_in_task + "']", 400)

def test_delete_tasks():
    #delete the task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Reparsing entity')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(2) #do not remove

def test_verify_redo():
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[@class = 'table icon']").click()
    #verify initial state
    #waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified' and text() = '" + word_01 + "']")
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified' and text() = '" + word_02 + "']")








