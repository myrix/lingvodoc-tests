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

def test_signed_top_menu():
    waitForXpath("//span[text() = 'Lingvodoc 3.0']", 15)
    #verify dashboard is not in top menu
    assert_equal(len(get_elements("//div[contains(@class, 'top_menu')]/span[text() = 'Dashboard']")), 0, "menu Dashboard should not be found")

#logout
def test_top_menu():
    logout()
    waitForXpath("//span[text() = 'Lingvodoc 3.0']", 15)
    waitForXpath("//div[text() = 'Sign In']")
    waitForXpath("//div[text() = 'Sign Up']")
    waitForXpath("//img[@class = 'icon-tasks']")
    waitForXpath("//div[text() = ' Eng']")
    #TBD: add more verification points and position, verify that we do not have Dashboard
    login(username)

#https://github.com/ispras/lingvodoc-react/issues/200
#https://github.com/ispras/lingvodoc-react/issues/117
def test_elements_overlapping():
    open_initial_page()
    # get elements to check
    banner = get_element("//div[contains(@class, 'fixed top_menu')]")
    page = get_element("//div[contains(@class, 'sc-ieecCq test_top_menu.py')]")
    # get locations
    banner_bottom = banner.location['y'] + banner.size['height']
    page_top = page.location['y'] + int(page.value_of_css_property('padding-top')[:-2])
    assert banner_bottom <= page_top, "Seems like elements overlap each other"
    #open dict
    dict_url = "/dictionary/657/3/perspective/657/4/edit"
    config.driver.get(server_url + dict_url)
    waitForXpath("//div[contains(text(), 'Total items:')]", 30)  #wait for table
    #get elements to check
    path = get_element("//div[contains(@class, 'breadcrumb lingvo-breadcrumbs')]")
    table = get_element("//div[contains(@class, 'lingvo-perspective-menu')]")
    #get locations
    path_top = path.location['y']
    path_bottom = path.location['y'] + path.size['height']
    table_top = table.location['y']
    assert banner_bottom <= path_top < path_bottom <= table_top, "Seems like elements overlap each other"

def test_localization():
    open_initial_page()
    check_localization()

#https://github.com/ispras/lingvodoc-react/issues/156
def test_low_resolution():
    open_initial_page()
    cdriver().set_window_size(512, 512)
    logo = get_element("//span[@class='lingvodoc-logo']")
    username = get_element("//span[@class = 'top_menu__signed-user']")
    usericon = get_element("//img[contains(@class, 'top_menu__signed-icon')]")
    eng = get_element("//div[contains(@class, 'top_menu__item_locale')]/div[text() = ' Eng']")
    flag = get_element("//div[contains(@class, 'top_menu__item_locale')]/i[@class = 'gb flag']")

    assert (not username.is_displayed()
            and usericon.is_displayed()
            and not eng.is_displayed()
            and flag.is_displayed()
            and logo.is_displayed())

#TBD: add more tests for
# user_submenu
# tasks_submenu
# languages_submenu