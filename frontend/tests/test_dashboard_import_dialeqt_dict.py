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

def test_import_dialeqt_dict():
    click_menu('Dashboard')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Import Dialeqt dictionary']/../a").click()
    waitForXpath("//label[text() = 'Create dictionary']", 10)
    waitForXpath("//label[text() = 'Update dictionary']", 10)
#TBD: add more verification points
