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

#https://github.com/ispras/lingvodoc-react/issues/173
def test_edit_profile_loc():
    check_localization(
        True,
        ["//span[@class = 'top_menu__signed-user']",
         "(//div[contains(@class, 'top_menu__item_user')]//a)[1]"],
        ["//i[@class = 'close icon']"],
    )
