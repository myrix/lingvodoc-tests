#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
sys.path.append('./config')
import config
from config import *

# https://github.com/ispras/lingvodoc-react/issues/450
def test_save_dictionary_dialog():
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")
    #open save dictionary dialog
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[6]/span[contains(text(),'Save dictionary')]")
    element.click()
    header_text = 'Save \'Dictionary of Yukonda dialect of Mansi\'?'
    text_value = waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Save')]", 10).text
    assert_equal(header_text, text_value)

def test_murkup_saving_task_zip():
    #set save_markup option ON
    waitForXpath("//div[contains(@class,'visible active')]//div/label[text() = 'Save markup']").click()
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']").click()
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")
    #close save dictionary dialog
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']").click()
    #open Tasks menu
    click_tasks_button()
    #verify zip file with murkup is generated
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.zip')]", 1000)
    waitForXpath("//div[@class='pushable']//div[text() = '(4/4) Finished']")

def test_delete_saving_tasks():
    #delete the 1st task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(1) #do not remove
    #verify 0 saving tasks
    waitForXpath("//h3[text() = 'No background tasks']")
    #close tasks sidebar by clicking on Tasks menu
    click_tasks_button()



 
