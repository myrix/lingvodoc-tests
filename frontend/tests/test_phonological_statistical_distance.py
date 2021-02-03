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


def test_phonological_statistical_distance_create():
    # https://github.com/ispras/lingvodoc-react/issues/259
    logout()
    login(admin, password)
    dictionary = 'Dictionary of Mansi language (collected by P.S.Pallas XVIII cent. from archive of M.A.Sjögren)'
    open_lexical_view(dictionary)
    config.driver.find_element_by_xpath("//div[text() = 'Tools']").click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Phonological statistical distance']"))).click()
    # Waiting for the page to load
    WebDriverWait(config.driver, 35).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Add perspective']")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Create']"))).click()
    # Check that there was a message about the successful completion of the operation
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Phonological statistical distance comparison is being computed. Please check out tasks for details.']")))

def test_phonological_delete_task():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 25).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Phonological statistical distance computation']/..//div[text() = '(1/1) Finished']")))
    # Check that there was no error message in the operation
    assert_xpath_found("//div[text() = 'Phonological statistical distance computation']/..//div[contains(text(), '(1/1) Finished (ERROR)')]",
                       timeout=5,
                       assert_msg="Error message <(1/1) Finished (ERROR)> found!")
    #delete task
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Phonological statistical distance computation']/..//button[contains(@class, 'delete-task-button')]"))).click()
    time.sleep(1)