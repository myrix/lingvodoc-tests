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

def test_lexical_save_dictionary_dialog():
    dictionary = u'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")
    #open save dictionary dialog
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[6]/span[contains(text(),'Save dictionary')]")
    element.click()
    header_text = u'Save \'Dictionary of Livvik dialect in Finland\'?'
    text_value = waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Save')]", 10).text
    assert_equal(header_text, text_value)
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save all']")
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']")
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Close']")
    waitForXpath("//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")
    #verify option
    waitForXpath("//div[contains(@class,'visible active')]//div/label[text() = 'Save sound recordings']")

def test_save_all():
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save all']").click()
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")

def test_save_sound_rec_on():
    #set option ON
    waitForXpath("//div[contains(@class,'visible active')]//div/label[text() = 'Save sound recordings']").click()
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']").click()
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")

def test_close_save_dialog():
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']").click()

def test_saving_task_xlsx():
    #open Tasks menu
    waitForXpath("//div/a[text() = 'Tasks']").click()
    waitForXpath("//div[@class='pushable']")
    #verify 
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]")
    #verify
    waitForXpath("//div[@class='pushable']//div[text() = '(4/4) Finished']", 250)
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.xlsx')]", 100)

def test_saving_task_zip():
    #verify zip file with sounds is generated
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.zip')]", 700)

def test_delete_saving_tasks():
    #delete the 1st task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'delete-task-button')]").click()
    time.sleep(1) #do not remove
    #delete the 2d task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'delete-task-button')]").click()
    time.sleep(1) #do not remove
    #verify 0 saving tasks
    waitForXpath("//h3[text() = 'No background tasks']")
    #close tasks sidebar by clicking on Tasks menu
    waitForXpath("//div/a[text() = 'Tasks']").click()

def test_unlogged_save_remove_task():
    logout()
    dictionary = u'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")
    #open save dictionary dialog
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[2]/span[contains(text(),'Save dictionary')]")
    element.click()
    #save only published, option is OFF
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']").click()
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")
    #close save dialog
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']").click()
    #open Tasks menu
    waitForXpath("//div/a[text() = 'Tasks']").click()
    waitForXpath("//div[@class='pushable']")
    #verify 
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]")
    #verify
    waitForXpath("//div[@class='pushable']//div[text() = '(4/4) Finished']", 200)
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.xlsx')]", 100)
    #delete the task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'delete-task-button')]").click()
    time.sleep(1) #do not remove
    #verify 0 saving tasks
    waitForXpath("//h3[text() = 'No background tasks']")



#TBD: 
# logout and save
# open generated file


 
