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

dictionary = 'Dictionary Upper Pelym dialect of Mansi language, author priest K.Slovcov,  1905'
dictionary_to_select_01 = 'Dictionary of Mansi language, compiled by archpriest Simeon Cherkalov (Solikamsk city, 1783)'

def distance_map_select_dictionary(dictionary):
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]", 20)
    #click Select dictionary
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//a//button", 3).click()
    waitForXpath("//h2[text() = '" + dictionary + "']", 30)

def expand_node_in_dictionary_tree(node_to_expand):
    scroll_to(waitForXpath("//div[@class = 'search-language-tree']//div[text() = '" + node_to_expand + "']", 3))
    waitForXpath("//div[@class = 'search-language-tree']//div[text() = '" + node_to_expand + "']/..//button", 3).click()

def test_distance_map_unavailable_for_nonadmin():
    logout()
    click_menu('Tools')
    #verify that distance map is not available for non-admin user #388
    assert_equal(get_element("//a/label[text() = 'Language genetic proximity map']"), None,
                 "Distance map should not be available for non-registered user")

    for url in '/distance_map', '/distance_map/selected_languages':
        cdriver().get(server_url + url)
        waitForXpath("//div[@class = 'header' and text() = 'Please sign in']", 60, before=3)

    login(username)
    open_initial_page()
    click_menu('Tools')
    waitForXpath("//a/label[text() = 'Language genetic proximity map']").click()
    waitForXpath("//div[@class = 'background-header']//h1[text() = 'Select a dictionary for analysis']", 60, before=3)
    cdriver().get(server_url + '/distance_map/selected_languages')
    waitForXpath("//div[@class = 'background-header']//h1[text() = 'Select a dictionary for analysis']", 60, before=3)


def test_select_1_dictionary_map_admin():
    logout()
    login(admin, password)
    submenu('Tools', 'Language genetic proximity map')
    waitForXpath("//h1[text() = 'Select a dictionary for analysis']", 150)
    distance_map_select_dictionary(dictionary)
    #TBD: verify list, search etc
    waitForXpath("//div[contains(@class, 'checkbox')]/label[. = 'Check all']").click()
    uncheck_all = get_element("//div[contains(@class, 'checked')]/label[. = 'Check all']")
    # uncheck_all if the checkbox is checked now
    if uncheck_all:
        uncheck_all.click()
    #expand the tree Uralic - Mansi - Western dialect
    expand_node_in_dictionary_tree('Uralic')
    expand_node_in_dictionary_tree('Mansi')
    expand_node_in_dictionary_tree('Western dialect')
    #select checkbox for 1 dictionary
    scroll_to(waitForXpath("//em[contains(text(),'" + dictionary_to_select_01 + "')]"))
    waitForXpath("//em[contains(text(),'" + dictionary_to_select_01 + "')]/../../..//div").click()
    #click Next
    waitForXpath("//a//button[text() = 'Next']", 3).click()
    #verify dots' titles on the map
    dot = waitForXpath("//div/img[1][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]", 50)
    assert_in(dictionary_to_select_01, dot.get_attribute("title"), "dots should contains title")
    dot2 = waitForXpath("//div/img[2][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]")
    assert_in(dictionary, dot2.get_attribute("title"), "dots should contains title")


#https://github.com/ispras/lingvodoc-react/issues/362
def test_dictionaries_by_default():

    cdriver().get(server_url + '/distance_map')
    wait_visible_click(
        "//span[text() = 'Dictionary of Komi-Yazva language']/"
        "following-sibling::a/button[text() = 'Select']",
        60)

    wait_visible("//label[contains(text(), 'Check all')]")

    ch_bxs = get_elements("//div[contains(@class, 'search-language-tree__checkbox')]/input")
    assert ch_bxs and not any(ch_bx.is_selected() for ch_bx in ch_bxs)


#https://github.com/ispras/lingvodoc-react/issues/293
def test_back_button():

    cdriver().get(server_url + '/distance_map')
    wait_visible_click(
        "//span[text() = 'Dictionary of Komi-Yazva language']/"
        "following-sibling::a/button[text() = 'Select']",
        60)

    wait_visible("//label[contains(text(), 'Check all')]")

    wait_visible_click("//button[text() = 'Next']")
    wait_visible("//div[contains(text(), 'No data found for analysis, please select another dictionary')]")

    wait_visible_click("//button[text() = 'Back']")
    wait_visible("//label[contains(text(), 'Check all')]")

    wait_visible_click("//button[text() = 'Back']")

    # And again.

    wait_visible_click(
        "//span[text() = 'Dictionary of Komi-Yazva language']/"
        "following-sibling::a/button[text() = 'Select']",
        60)

    wait_visible("//label[contains(text(), 'Check all')]")

    wait_visible_click("//button[text() = 'Next']")
    wait_visible_click("//button[text() = 'Return to tree']")

    wait_visible("//h1[text() = 'Select a dictionary for analysis']", 60)


#https://github.com/ispras/lingvodoc-react/issues/290
def test_select_dictionary():
    cdriver().get(server_url + '/distance_map')
    waitForXpath("//h1[text() = 'Select a dictionary for analysis']", 60)
    dicts = get_elements("//span[@class = 'dict-name']")
    select_en = get_elements("//button[text() = 'Select']")
    waitForXpath("//div[contains(@class, 'top_menu__item_locale')]").click()
    waitForXpath(f"//i[@class = 'ru flag']").click()
    select_ru = get_elements("//button[text() = 'Выбрать']")
    waitForXpath("//div[contains(@class, 'top_menu__item_locale')]").click()
    waitForXpath(f"//i[@class = 'gb flag']").click()
    assert len(dicts) == len(select_en) == len(select_ru), "Not every dictionary has 'Select' button"

#TBD: add more scenario


