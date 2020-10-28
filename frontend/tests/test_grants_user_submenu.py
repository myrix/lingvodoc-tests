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


def test_user_topmenu_grants_date():
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'right menu']/div")))
    element.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'Grants']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr[1]/td[position() = 6 and text() = '2015.01.01']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr[1]/td[position() = 7 and text() = '2017.01.31']")))


    #TBD: add more verification points (header names, table content)

