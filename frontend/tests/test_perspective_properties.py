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

perspective_path = "/dictionary/4003/17/perspective/4003/21/edit"

def test_properties_set():
    # https://github.com/ispras/lingvodoc-react/issues/460
    logout()
    login(admin, password)

    cdriver().get(server_url + perspective_path)
    click_lexical_properties()
    wait_visible(
        "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
        "div[text()='Translations']/../"
        "div[text()='Fields']")
                                                                                       
    #modify options (set option has linked field, select Sound)

    wait_visible_click("(//div[contains(@class,'ui checkbox')]//label)[2]")
    wait_visible("(//div[contains(@class,'ui checked')]//label)[2]")

    wait_visible_click("(//div[contains(@class,'ui checked')]/following-sibling::div)[2]")
    wait_visible_click("(//span[text()='Sound (Sound)'])[2]")
    wait_visible("//div[text()='Sound (Sound)']")

    click_button_in_dialog('Close', wait_to_close = True)

    #reopen
    click_lexical_properties()

    # verify that modified options are still there
    wait_visible("(//div[contains(@class,'ui checked')]//label)[2]")
    wait_visible("//div[text()='Sound (Sound)']")

def test_properties_unset_option():
    cdriver().get(server_url + perspective_path)
    click_lexical_properties()
    wait_visible(
        "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
        "div[text()='Translations']/../"
        "div[text()='Fields']")
                                                                                       
    #modify options (unset option has linked field)

    wait_visible_click("(//div[contains(@class,'ui checked')]//label)[2]")
    click_button_in_dialog('Close')

    #reopen
    click_lexical_properties()

