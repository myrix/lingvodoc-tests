#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_properties_set():
    # https://github.com/ispras/lingvodoc-react/issues/460
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/4003/17/perspective/4003/21/edit")
    time.sleep(5)
    click_lexical_properties()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
                                                                                       "div[text()='Translations']/../"
                                                                                       "div[text()='Fields']")))
                                                                                       
    #modify options (set option has linked field, select Sound)
    config.driver.find_element(By.XPATH, "(//div[contains(@class,'ui checkbox')]//label)[1]").click()
    time.sleep(1)
    config.driver.find_element(By.XPATH, "(//div[contains(@class,'ui checked')]//label)[1]")
    config.driver.find_element(By.XPATH, "(//div[contains(@class,'ui checked')]/following-sibling::div)[1]").click()
    config.driver.find_element(By.XPATH, "(//span[text()='Sound (Sound)'])[2]").click()
    config.driver.find_element(By.XPATH, "//div[text()='Sound (Sound)']")
    click_button_in_dialog('Close')
    #reopen
    click_lexical_properties()
    # verify that modified options are still there
    time.sleep(2) #do not remove
    config.driver.find_element(By.XPATH, "(//div[contains(@class,'ui checked')]//label)[1]")
    config.driver.find_element(By.XPATH, "//div[text()='Sound (Sound)']")

def test_properties_unset_option():
    config.driver.get(server_url + "/dictionary/4003/17/perspective/4003/21/edit")
    time.sleep(5) #do not remove
    click_lexical_properties()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
                                                                                       "div[text()='Translations']/../"
                                                                                       "div[text()='Fields']")))
                                                                                       
    #modify options (unset option has linked field)
    config.driver.find_element(By.XPATH, "(//div[contains(@class,'ui checked')]//label)[1]").click()
    click_button_in_dialog('Close')
    #reopen
    click_lexical_properties()

