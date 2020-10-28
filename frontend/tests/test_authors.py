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


def test_authors_open():
    click_menu('Lingvodoc creators')
    text_to_verify = u'Lingvodoc creators'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//p[text() = '" + text_to_verify + "']")))

def test_authors_participant_01():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Норманская Юлия Викторовна']")))
    href_to_verify = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Норманская Юлия Викторовна']/../.."))).get_attribute("href")
    assert_in("http://iling-ran.ru/main/scholars/normanskaya", href_to_verify)

#TBD: verify links, verify contacts