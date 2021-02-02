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
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'" + dictionary + "')]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")))
    #open save dictionary dialog
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/div[5]/span[contains(text(),'Save dictionary')]")))
    element.click()
    header_text = u'Save \'Dictionary of Livvik dialect in Finland\'?'
    text_value = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Save')]"))).text
    assert_equal(header_text, text_value)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save all']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Close']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")))
    #verify option
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/label[text() = 'Save sound recordings']")))

def test_save_all():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save all']"))).click()
    #verify notification msg
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")))

def test_save_sound_rec_on():
    #set option ON
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/label[text() = 'Save sound recordings']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']"))).click()
    #verify notification msg
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")))

def test_close_save_dialog():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()

def test_saving_task_xlsx():
    #open Tasks menu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']")))
    #verify 
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[contains(text(),'Saving dictionary')]")))
    #verify
    WebDriverWait(config.driver, 250).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[text() = '(4/4) Finished']")))
    WebDriverWait(config.driver, 100).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//a[contains(text(), '.xlsx')]")))

def test_saving_task_zip():
    #verify zip file with sounds is generated
    WebDriverWait(config.driver, 700).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//a[contains(text(), '.zip')]")))

def test_delete_saving_tasks():
    #delete the 1st task
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'delete-task-button')]"))).click()
    time.sleep(1) #do not remove
    #delete the 2d task
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'delete-task-button')]"))).click()
    time.sleep(1) #do not remove
    #verify 0 saving tasks
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'No background tasks']")))
    #close tasks sidebar by clicking on Tasks menu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()

def test_unlogged_save_remove_task():
    logout()
    dictionary = u'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'" + dictionary + "')]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'" + dictionary + "')]/..//div[contains(@class,'menu transition visible')]")))
    #open save dictionary dialog
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/div[2]/span[contains(text(),'Save dictionary')]")))
    element.click()
    #save only published, option is OFF
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/button[text() = 'Save only published']"))).click()
    #verify notification msg
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@id = 'root']//div[contains(text(),'" + Saving_dictionary + "')]")))
    #close save dialog
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()
    #open Tasks menu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']")))
    #verify 
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[contains(text(),'Saving dictionary')]")))
    #verify
    WebDriverWait(config.driver, 200).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[text() = '(4/4) Finished']")))
    WebDriverWait(config.driver, 100).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//a[contains(text(), '.xlsx')]")))
    #delete the task
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']//div[contains(text(),'Saving dictionary')]/../button[contains(@class,'delete-task-button')]"))).click()
    time.sleep(1) #do not remove
    #verify 0 saving tasks
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'No background tasks']")))



#TBD: 
# logout and save
# open generated file


 
