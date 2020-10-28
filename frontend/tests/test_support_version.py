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
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Version']/../a"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'version-block']//h1[text() = 'Version']")))

def test_backend_version():    
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Backend:']")))
    element_text = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Backend:']/./following-sibling::span"))).text
    assert_true(element_text)

def test_frontend_version():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Frontend:']")))
    element_text = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Frontend:']/./following-sibling::span"))).text
    assert_true(element_text)

