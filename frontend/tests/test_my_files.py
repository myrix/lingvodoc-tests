#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
import os
from config import *

def test_open_my_files():
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'right menu']/div")))
    element.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'My files']"))).click()

def test_browse():
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[1]/th/button[text() = '" + Browse + "']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[1]/th/div[2]/div[text() = 'PDF file']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[1]/th/button[text() = '" + Upload +"']")))

def test_header():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[2]/th[1][text() = 'Name']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[2]/th[2][text() = 'Type']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[2]/th[3][text() = 'Created']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[2]/th[4][text() = 'Actions']")))

def test_search():
    search_string = u'Социолингвистическая информация о нарымском диалекте селькупского языка.pdf'
    search_input = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder = '" + Search + "']")))
    search_input.clear()
    search_input.send_keys(search_string)
    #verify 1 match
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr/td/a[text() = '" + search_string + "']")))
    assert_equal(len(config.driver.find_elements_by_xpath("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def test_add_csv_file():
    #verify that button Upload is disabled
    cl = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[1]/th/button[text() = 'Upload']"))).get_attribute("class")
    assert_in("disabled", cl)
    #verify Browse button
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[1]/th/button[text() = 'Browse...']")))
    
    file_to_upload = u'ненецкий 1.csv'
    text_to_enter = '/files/' + file_to_upload
    input_element = config.driver.find_element_by_xpath("//input[@id='file-select']") 
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + text_to_enter)
    #select Starling option
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table//div[contains(@class, 'basic button dropdown')]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table//div[contains(@class, 'visible menu transition')]//span[text() = 'Starling']"))).click()
    #click Upload
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//table/thead/tr[1]/th/button[text() = 'Upload']"))).click()
    #verify that file is uploaded
    my_file_search(file_to_upload)
    time.sleep(2)
    #verify 1 match
    assert_equal(len(config.driver.find_elements_by_xpath("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def test_remove_uploaded_file():
    #click remove button
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr[1]//button[text() = 'Remove']"))).click()
    time.sleep(1) #do not remove
    #verify 0 
    assert_equal(len(config.driver.find_elements_by_xpath("//table/tbody/tr")), 0, "we should have nothing in the table")



#TBD: verify content of the table, 
# Ordering
# open Import starlink 
# close dialog
# 381 -  import of Excel-exported CSVs in 'Import Starling dictionaries'



