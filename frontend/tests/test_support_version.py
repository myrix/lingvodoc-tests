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
from config import *

def test_version_open():
    click_menu('Support')
    time.sleep(1) #do not remove
    waitForXpath("//a/label[text() = 'Version']/..", 3).click()
    waitForXpath("//div[contains(@class, 'version-block')]//h1[text() = 'Version']")

def test_backend_version():    
    waitForXpath("//span[text() = 'Backend:']")
    element_text = waitForXpath("//span[text() = 'Backend:']/following-sibling::span").text #753
    assert_true(element_text)

def test_frontend_version():
    waitForXpath("//span[text() = 'Frontend:']")
    element_text = waitForXpath("//span[text() = 'Frontend:']/following-sibling::span").text
    assert_true(element_text)

# https://github.com/ispras/lingvodoc-react/issues/453
def test_uniparser_versions():
    element_text = waitForXpath("//span[starts-with(text(), 'uniparser-')]/following-sibling::span").text
    assert_true(element_text)

def test_back():
    config.driver.back()
    time.sleep(1)
    waitForXpath("//a/label[text() = 'Version']")
