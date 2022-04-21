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

user_login_01 = "test" #already exists
user_fio_01 = "test"
user_email_01 = "dvv@em70.ru"
user_pw_01 = password
email_existing_01 = "nadezhday@ispras.ru"

#https://github.com/ispras/lingvodoc-react/issues/706
def test_edit_profile_error():
    logout()
    login(user_login_01, user_pw_01)
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_fio_01 +"']", 30)
    click_submenu_command(user_fio_01, 'Edit profile')
    #verify data in Edit profile dialog
    assert_equal(user_email_01, waitForXpath("//input[@placeholder='Email']").get_attribute("value"))
    assert_equal(user_fio_01, waitForXpath("//input[@placeholder='Full name']").get_attribute("value"))
    #modify Email (use another already existing email: )
    set_text("//input[@placeholder = 'Email']", email_existing_01)
    waitForXpath("//form//button[text() = 'Submit']").click()
    #verify error
    waitForXpath("//div[contains(text(), 'The user with this email is already registered')]")
