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

def file_to_upload_with_browse(file_to_upload):
    input_element = config.driver.find_element_by_xpath("//input[@id='file-select']") 
    config.driver.execute_script("arguments[0];", input_element)
    input_element.send_keys(os.getcwd() + file_to_upload)

def click_convert_button():
    waitForXpath("//button[contains(@class, 'green button') and text() = 'Convert']").click()


# https://github.com/ispras/lingvodoc-react/issues/545
def test_docx2eaf_01():
    config.driver.get(server_url + "/docx2eaf")
    time.sleep(5) #do not remove
    #verify Browse button
    waitForXpath("//button[text() = 'Browse...']")
    #verify that Convert button is disabled
    waitForXpath("//button[contains(@class, 'disabled') and text() = 'Convert']")

    file_to_use = '/files/' + 'Чертыкова_Беседы_14.09.2019_545.docx'
    file_to_upload_with_browse(file_to_use)
    #verify that Convert button becomes enabled and click it
    click_convert_button()
    #verify four files
    waitForXpath("//div[text() = 'Converted successfully']", 50)
    waitForXpath("//a[text() = '.eaf file']")
    waitForXpath("//a[text() = 'check .txt']")
    waitForXpath("//a[text() = 'check .docx']")
    waitForXpath("//a[text() = 'alignment .docx']")

def test_docx2eaf_02():
    config.driver.get(server_url + "/docx2eaf")
    time.sleep(5) #do not remove
    #verify Browse button
    waitForXpath("//button[text() = 'Browse...']")
    #select file and then set options
    file_to_use = '/files/' + 'Маркешта Святой Іôванӷели (2).docx'
    file_to_upload_with_browse(file_to_use)
    #set option All tables option
    waitForXpath("//label[text() = 'All tables']/..").click()
    click_convert_button()
    #verify two files
    waitForXpath("//div[text() = 'Converted successfully']", 100)
    waitForXpath("//a[text() = '.eaf file']")
    waitForXpath("//a[text() = 'check .txt']")

def test_docx2eaf_03():
    config.driver.get(server_url + "/docx2eaf")
    time.sleep(5) #do not remove
    #verify Browse button
    waitForXpath("//button[text() = 'Browse...']")
    #set option Separate by paragraphs option and then select file
    waitForXpath("//label[text() = 'Separate by paragraphs']/..").click()
    file_to_use = '/files/' + 'Деяния_апостолов_2_часть_Якутский.docx'
    file_to_upload_with_browse(file_to_use)
    click_convert_button()
    #verify two files
    waitForXpath("//div[text() = 'Converted successfully']", 50)
    waitForXpath("//a[text() = '.eaf file']")
    waitForXpath("//a[text() = 'check .txt']")

def test_docx2eaf_04():
    config.driver.get(server_url + "/docx2eaf")
    time.sleep(5) #do not remove
    #verify Browse button
    waitForXpath("//button[text() = 'Browse...']")
    #set options (All tables, Separate by paragraphs, No header, No parsing) #632
    waitForXpath("//label[text() = 'All tables']/..").click()
    waitForXpath("//label[text() = 'Separate by paragraphs']/..").click()
    waitForXpath("//label[text() = 'No header']/..").click()
    waitForXpath("//label[text() = 'No parsing']/..").click()
    file_to_use = '/files/' + 'Сказки_Рамстенд Г.Й..docx'
    file_to_upload_with_browse(file_to_use)
    click_convert_button()
    #verify two files
    waitForXpath("//div[text() = 'Converted successfully']", 500)
    waitForXpath("//a[text() = '.eaf file']")
    waitForXpath("//a[text() = 'check .txt']")
