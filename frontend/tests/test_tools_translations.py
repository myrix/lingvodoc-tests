#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

date_stamp = str(datetime.datetime.now())[-4:]
translation_en_01 = 'AutoTest translation' + date_stamp
translation_ru_01 = 'AutoTest перевод' + date_stamp
updated = '_updated'
translation_gist_01 = 'abc'
translation_gist_01_uppercase = 'ABC'
narym = 'Narym dialect. Dictionary of the Selkup monument  "Материалы для ознакомления с наречием ' \
        'остяков Нарымского края" by St. Macarius (Nevsky) (1884).'
regexpr_01_invalid = '*invalid_search_string'
regexpr_02 = '^' + translation_en_01 + updated + '$'


def translation_save(translation):

    # Click 'Save'.

    wait_visible_click("//h4[text() = '" + translation + "']/..//button[text() = 'Save']")

    # Wait for the save to complete.

    wait_visible(
        "//h4[text() = '" + translation + "']/..//"
        "button[text() = 'Save' and contains(@class, 'disabled')]")


def test_open_tools_translations():
    logout()
    login(admin,password)
    #login as admin
    submenu('Tools', 'Edit translations')
    ### 551
    waitForXpath("//a[@class = 'active item' and text() = 'Perspective']")
    waitForXpath("//h1[text() = 'Perspective']")
    ### 563
    waitForXpath("//div/a[text() = 'All']").click()
    waitForXpath("//div[starts-with(text(), 'Total items:')]")
    ###
    #verify menu
    waitForXpath("//div/a[text() = 'Perspective']").click()


def test_add_new_translation_gist():

    wait_visible("//button[text() = 'Add new translation gist']").click() #659
    set_text("//button[text() = 'Add new translation gist']/../div[1]//textarea", translation_en_01)
    wait_visible_click("//h4[text() = '" + translation_en_01 + "']/..//button[text() = 'Add Translation']")
    set_text("//h4[text() = '" + translation_en_01 + "']/..//../div[1]/div[2]//textarea", translation_ru_01)

    translation_save(translation_en_01)

    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']")), 1)


def test_f5_verify_added_gists():

    # F5, wait for initialized page.
    config.driver.refresh()
    search_translation(translation_en_01)

    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']")), 1)


def test_edit_ru_translation():
    #edit ru value
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']").click()
    set_text("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']", translation_ru_01 + updated)

    translation_save(translation_en_01)

    #F5 and verify
    config.driver.refresh()
    search_translation(translation_en_01)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + updated + "']")), 1)

def test_edit_en_translation():
    #edit ru value
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']").click()
    set_text("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']", translation_en_01 + updated)

    translation_save(translation_en_01 + updated)

    #F5 and verify
    config.driver.refresh()
    search_translation(translation_en_01, True)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_en_01 + updated + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_ru_01 + updated + "']")), 1)

def test_delete_ru_translation():
    #delete ru
    waitForXpath("//textarea[text() = '" + translation_ru_01 + updated + "']/../..//button[contains(@class, 'lingvo-button-atom-delete')]").click() #556

    translation_save(translation_en_01 + updated)

    #F5 and verify
    config.driver.refresh()
    search_translation(translation_en_01)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_en_01 + updated + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_ru_01 + updated + "']")), 0)

def test_translation_all():
    #open All
    waitForXpath("//div/a[text() = 'All']").click()
    #search with case-sensitive option ON
    search_translation(translation_gist_01, wait_to_add_new = False) #727
    #verify gists found
    waitForXpath("//h4[contains(text(), '" + translation_gist_01_uppercase + "')]", 20)

    ### https://github.com/ispras/lingvodoc-react/issues/756
    search_translation(narym, wait_to_add_new = False)
    # verify gists found
    waitForXpath("//h4[contains(text(), '" + narym + "')]", 20)
    ###

    #search with case-sensitive option OFF
    search_translation(
        translation_gist_01,
        case_sensitive = True,
        wait_to_add_new = False) #727

    #verify gists found
    waitForXpath("//h1[text() = 'No translations.']")
    #verify that we do not have add a new gist button in All tab
    assert_equal(len(get_elements("//button[text() = 'Add new translation gist']")), 0) #765
    assert_equal(len(get_elements("//h4[contains(text(), '" + translation_gist_01_uppercase + "')]")), 0)

def test_regular_expr_01_invalid():
    #open All
    waitForXpath("//div/a[text() = 'Perspective']").click()
    #search invalid
    search_translation(regexpr_01_invalid, wait_to_add_new = False) #737
    #verify nothing is found
    waitForXpath("//h1[text() = 'No translations.']")
    waitForXpath("//button[text() = 'Add new translation gist']") #735
    #Regular expression option ON
    waitForXpath("//label[text()='Regular expression']").click()
    waitForXpath("//div[contains(text(), 'Invalid regular expression')]")

def test_regular_expr_02():
    #search exact 
    search_translation(regexpr_02) #737
    #verify gists found
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_en_01 + updated + "']")), 1)

#https://github.com/ispras/lingvodoc-react/issues/473
def test_overlapping():
    cdriver().get(server_url + "/edit_translations")
    top_menu = waitForXpath("//div[contains(@class, 'top_menu')]")
    translat = waitForXpath("//div[contains(@class, 'lingvo-translations-menu')]")
    assert translat.rect['y'] > top_menu.rect['y'] + top_menu.rect['height']

#https://github.com/ispras/lingvodoc-react/issues/744
#https://github.com/ispras/lingvodoc-react/issues/746
def test_change_language_translation():
    language = 'Dolgan'
    language_renamed = language + date_stamp
    for _ in 1,2:
        cdriver().get(server_url + '/edit_translations')
        waitForXpath(
            "//div[@class = 'lingvo-translations-menu']//a[text() = 'Language']").click()
        set_text("//input[@placeholder = 'Search']", language, enter=True)
        set_text(f"//textarea[text() = '{language}']", language_renamed)

        translation_save(language_renamed)

        cdriver().get(server_url + '/dictionaries_all')
        waitForXpath(f"//button[contains(text(), '{language_renamed}')]")
        (language,language_renamed) = (language_renamed,language)

#https://github.com/ispras/lingvodoc-react/issues/557
def test_languages_order():
    right_order = {
        'English': 0,
        'Russian (Русский)': 1,
        'Finnish (Suomi)': 2,
        'French (Français)': 3,
        'German (Deutsch)': 4,
    }
    cdriver().get(server_url + '/edit_translations')
    buttons = get_elements("//div[@class = 'lingvo-translations-menu']//a")
    for btn in buttons:
        btn.click()
        segments = get_elements("//div[@class = 'lingvo-gist']")
        for seg in segments:
            langs = seg.find_elements(By.XPATH, ".//div[contains(@class, 'lingvo-gist-elem_language')]/div[1]")
            #print([f"{lan.text} ({right_order[lan.text]})" for lan in langs])
            real_order=[right_order[lan.text] for lan in langs]
            assert sorted(real_order) == real_order, "Order of languages in translation gists is not correct"


def test_translations_after_deletion():

    new_translation = 'New translation'
    rus_translation = 'Rus translation'
    svc_btn = "//div[@class = 'lingvo-translations-menu']//a[text() = 'Service']"
    first_gist = "(//div[@class = 'lingvo-gist'])[1]"
    save = first_gist + "//button[text() = 'Save']"
    save_disabled = first_gist + "//button[text() = 'Save' and contains(@class, 'disabled')]"
    rus = first_gist + "//div[text() = 'Russian (Русский)']"
    del_rus = rus + "/../../following-sibling::div[@class = 'lingvo-atom-grid__delete']"

    def add_translation(translation):
        waitForXpath(first_gist + "//button[text() = 'Add Translation']").click()
        set_text(first_gist + "//textarea[not(text())]", translation)

    def del_translation(translation):
        waitForXpath(
            first_gist +
            f"//textarea[text() = '{translation}']/../following-sibling::div[@class = 'lingvo-atom-grid__delete']"
        ).click()

    # https://github.com/ispras/lingvodoc-react/issues/560
    cdriver().get(server_url + '/edit_translations')
    wait_visible_click(svc_btn)

    #add new translation, delete russian translation and save
    add_translation(new_translation)
    wait_visible_click(del_rus)
    wait_not_visible(rus)
    wait_clickable_click(save)
    wait_visible(save_disabled)

    #check for amount of new translations
    refresh()
    wait_visible_click(svc_btn)
    wait_visible("//button[text() = 'Add new translation gist']")

    rus_fld = get_elements(first_gist + f"//textarea[text() = '{rus_translation}']")
    new_fld = get_elements(first_gist + f"//textarea[text() = '{new_translation}']")
    assert len(rus_fld) == 0, "Russian translation is not expected now"
    assert len(new_fld) == 1, "Not expected number of new translations"
    del_translation(new_translation)

    # https://github.com/ispras/lingvodoc-react/issues/658
    #add russian translation
    #save and delete russian translation

    add_translation(rus_translation)
    wait_visible_click(save)
    wait_visible(save_disabled)

    del_translation(rus_translation)
    wait_visible_click(save)
    wait_visible(save_disabled)

    #check and try to add russian translation again

    rus_fld = get_elements(first_gist + f"//textarea[text() = '{rus_translation}']")
    assert len(rus_fld) == 0, "Russian translation is not expected now"

    add_translation(rus_translation)
    wait_visible_click(save)
    wait_visible(save_disabled)

    rus_fld = get_elements(first_gist + f"//textarea[text() = '{rus_translation}']")
    assert len(rus_fld) == 1, "Russian translation is expected now"

