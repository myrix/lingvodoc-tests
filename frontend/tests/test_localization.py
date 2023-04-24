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

#https://github.com/ispras/lingvodoc-react/issues/496
def test_user_context_loc():
    logout()
    login(admin)
    check_localization(
        root_xpath="//div[contains(@class, 'top_menu__item_admin')]",
        to_exclude=["//span[@class = 'top_menu__signed-user']"],
        comment="User context menu"
    )

#https://github.com/ispras/lingvodoc-react/issues/173
def test_edit_profile_loc():
    check_localization(
        root_xpath="//div[contains(@class, 'lingvo-modal-content')]",
        click_before=["//span[@class = 'top_menu__signed-user']",
                      "(//div[contains(@class, 'top_menu__item_user')]//a)[1]"],
        click_after=["//i[@class = 'close icon']"],
        comment="User profile"
    )

#https://github.com/ispras/lingvodoc-react/issues/173
def test_map_search_loc():
    config.driver.get(server_url + '/map_search')
    check_localization(to_exclude=["//div[@class = 'leaflet']"],
                       comment="Map search")

#https://github.com/ispras/lingvodoc-react/issues/173
def test_create_corpus_loc():
    config.driver.get(server_url + '/create_corpus')
    check_localization(click_before=["//a[contains(@class, 'link step')][3]",
                                     "//button[contains(@class, 'positive')]"],
                                     comment="Add perspectives")

#https://github.com/ispras/lingvodoc-react/issues/120
#https://github.com/ispras/lingvodoc-react/issues/482
def test_view_dict_loc():
    config.driver.get(server_url + '/dictionaries_all')
    check_localization(comment="/dictionaries_all")
    config.driver.get(server_url + '/dictionaries_all?grant')
    check_localization(comment="/dictionaries_all?grant")
    config.driver.get(server_url + '/dictionaries')
    check_localization(to_exclude=["//div[contains(@class, 'lingvo-dashboard-elem_main')]/div[1]"],
                       comment="/dictionaries")
    config.driver.get(server_url + '/dictionary/657/3/perspective/657/4/view')
    check_localization(to_exclude=["//span[@class = 'lingvo-entry-content']"],
                       comment="Lexical view")

#https://github.com/ispras/lingvodoc-react/issues/871
def test_cognate_loc():
    cdriver().get(server_url + '/dictionary/657/3/perspective/657/4/view')
    tools = "//div[contains(@class, 'lingvo-dropdown-item_tools')]"
    cognates = ["Cognate acoustic analysis",
                "Cognate analysis",
                "Cognate multi-language analysis",
                "Cognate multi-language reconstruction",
                "Cognate multi-language suggestions",
                "Cognate reconstruction",
                "Cognate suggestions"]
    for num, comment in enumerate(cognates):
        check_localization(
            root_xpath="//div[contains(@class, 'lingvo-modal2')]",
            click_before=[tools, f"{tools}//div[@class = 'item'][{num+1}]"],
            click_after=["//i[@class = 'close icon']"],
            comment=comment
        )

#https://github.com/ispras/lingvodoc-react/issues/231
def test_merge_suggestions_loc():
    cdriver().get(server_url + '/dictionary/1733/13474/perspective/1733/13475/merge')
    waitForXpath("//a[text() = 'Merge suggestions']", 15, before=2)
    waitForXpath("//button[text() = 'View suggestions']", 10).click()
    waitForXpath("//div[contains(text(), 'Group #0')]", 10, before=2)
    check_localization(to_exclude=["//span[@class = 'lingvo-entry-content']"],
                       comment='Merge suggestions')

#https://github.com/ispras/lingvodoc-react/issues/119
def test_user_sign_loc():
    logout()
    check_localization(
        root_xpath="//div[contains(@class, 'lingvo-modal-content')]",
        click_before=["//div[@class = 'sign_up']"],
        click_after=["//i[@class = 'close icon']"],
        comment="User sign up"
    )
    check_localization(
        root_xpath="//div[contains(@class, 'lingvo-modal-content')]",
        click_before=["//div[@class = 'sign_in']"],
        click_after=["//i[@class = 'close icon']"],
        comment="User sign in"
    )

#https://github.com/ispras/lingvodoc-react/issues/723
def test_localization_lag():
    waitForXpath("//div[contains(@class, 'top_menu__item_locale')]", 15).click()
    waitForXpath("//i[@class = 'ru flag']", before=1).click()
    waitForXpath("//label[text() = 'Языковые базы данных']", 0.1, before=0)
    waitForXpath("//div[contains(@class, 'top_menu__item_locale')]", 15).click()
    waitForXpath("//i[@class = 'gb flag']", before=1).click()
    waitForXpath("//label[text() = 'Language databases']", 0.1, before=0)

#https://github.com/ispras/lingvodoc-react/issues/626
def test_creators_loc():
    cdriver().get(server_url + '/authors')
    check_localization(comment="Lingvodoc creators")

#https://github.com/ispras/lingvodoc-react/issues/343
def test_grants_info_loc():
    cdriver().get(server_url + '/grants_info')
    check_localization(to_exclude=["//div[contains(@class, 'lingvo-container_margin-auto')]",
                                   "//div[contains(@class, 'lingvodoc-page__footer')]"],
                       comment='/grants_info')
