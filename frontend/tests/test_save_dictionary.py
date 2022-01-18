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

dictionary = 'Dictionary of Alexandrowo dialect of Khanty language (village Novonikol' #/dictionary/866/5/perspective/866/6/view #546

# https://github.com/ispras/lingvodoc-react/issues/282

def test_lexical_save_dictionary_dialog():
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")
    #open save dictionary dialog
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[6]/span[contains(text(),'Save dictionary')]")
    element.click()
    text_value = waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Save')]", 10).text
    assert_in(dictionary, text_value)
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save all']")
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']")
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Close']")
    waitForXpath("//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")
    #verify option
    waitForXpath("//div[contains(@class,'visible active')]//div/label[text() = 'Save sound recordings']")

def test_save_all():
    click_button_in_dialog('Save all')
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")

def test_save_sound_rec_on():
    #set option ON
    waitForXpath("//div[contains(@class,'visible active')]//div/label[text() = 'Save sound recordings']").click()
    click_button_in_dialog('Save only published')
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")

def test_close_save_dialog():
    click_button_in_dialog('Close')

def test_saving_task_xlsx():
    #open Tasks menu
    click_tasks_button()
    waitForXpath("//div[@class='pushable']")
    #verify 
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary (with unpublished)')]")
    waitForXpath("//div[@class='pushable']//div[text() = '(4/4) Finished']", 250)
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.xlsx')]", 100)

def test_saving_task_zip():
    #verify zip file with sounds is generated
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary (published only, with sound)')]")
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.zip')]", 250)

def test_delete_saving_tasks():
    #delete the 1st task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary (with unpublished)')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(1) #do not remove
    #delete the 2d task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary (published only, with sound)')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(1) #do not remove
    #verify 0 saving tasks
    assert_equal(len(get_elements("//div[@class='pushable']//div[contains(text(),'Saving dictionary (published only, with sound)')]")), 0, "Task should be deleted")
    #close tasks sidebar by clicking on Tasks menu
    click_tasks_button()

def test_unlogged_save_remove_task():
    logout()
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")
    #open save dictionary dialog
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[3]/span[contains(text(),'Save dictionary')]")
    element.click()
    #save only published, option is OFF
    click_button_in_dialog('Save only published')
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")
    #close save dialog
    click_button_in_dialog('Close')
    #open Tasks menu
    click_tasks_button()
    waitForXpath("//div[@class='pushable']")
    #verify 
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary (published only)')]")
    #verify
    waitForXpath("//div[@class='pushable']//div[text() = '(4/4) Finished']", 200)
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.xlsx')]", 100)
    #delete the task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary (published only)')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(2) #do not remove
    #verify 0 saving tasks
    assert_equal(len(get_elements("//div[@class='pushable']//div[contains(text(),'Saving dictionary (published only)')]")), 0, "Task should be deleted")


#TBD: 
# open generated file


 
