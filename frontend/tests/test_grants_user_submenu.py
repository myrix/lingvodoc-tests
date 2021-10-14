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
    element = waitForXpath("//div[@class = 'right menu']/div", 10)
    element.click()
    waitForXpath("//a[text() = 'Grants']").click()
    waitForXpath("//table/tbody/tr[*]/td[position() = 6 and text() = '2015.01.01']")
    waitForXpath("//table/tbody/tr[*]/td[position() = 7 and text() = '2017.01.31']")


    #TBD: add more verification points (header names, table content)

