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


def test_unauth_valency():
    logout()
    click_menu('Tools')
    time.sleep(1) #do not remove
    #verify perspective selection
    assert_equal(len(get_elements("//a/label[text() = 'Verb valency']")), 0, "Valency should not be available for unauth user") #679











