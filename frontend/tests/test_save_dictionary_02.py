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

# https://github.com/ispras/lingvodoc-react/issues/450
def test_save_dictionary_dialog():
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")
    #open save dictionary dialog
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[6]/span[contains(text(),'Save dictionary')]")
    element.click()
    text_value = waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Save')]", 10).text
    assert_in(dictionary, text_value)
    ### 277
    total_size = cdriver().get_window_size()
    modal_size = waitForXpath("//div[contains(@class, 'lingvo-modal2')]").rect
    assert abs(modal_size['x'] + modal_size['width'] / 2 - total_size['width'] / 2) < 10
    ###

def test_murkup_saving_task_zip():
    #set save_markup option ON
    waitForXpath("//div[contains(@class,'visible active')]//div/label[text() = 'Save markup']").click()
    click_button_in_dialog('Save only published')
    #verify notification msg
    waitForXpath("//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")
    #close save dictionary dialog
    click_button_in_dialog('Close')
    #open Tasks menu
    click_tasks_button()
    #verify zip file with murkup is generated
    waitForXpath("//div[@class='pushable']//a[contains(text(), '.zip')]", 200)
    waitForXpath("//div[@class='pushable']//div[text() = '(4/4) Finished']")

def test_delete_saving_tasks():
    #delete the task
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(2) #do not remove
    #verify 0 saving tasks
    assert_equal(len(get_elements("//div[@class='pushable']//div[contains(text(),'Saving dictionary')]")), 0, "Task should be deleted")
    #close tasks sidebar by clicking on Tasks menu
    click_tasks_button()



 
