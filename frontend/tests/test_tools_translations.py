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


def test_open_tools_translations():
    logout()
    login(admin,password)
    #login as admin
    submenu('Tools', 'Edit translations')
    time.sleep(1) #do not remove
    ### 551
    waitForXpath("//a[@class = 'active item' and text() = 'Perspective']")
    waitForXpath("//h1[text() = 'Perspective']")
    ### 563
    waitForXpath("//div/a[text() = 'All']").click()
    waitForXpath("//div[starts-with(text(), 'Total items:')]", 2)
    ###
    #verify menu
    waitForXpath("//div/a[text() = 'Perspective']").click()

def test_add_new_translation_gist():
    waitForXpath("//button[text() = 'Add new translation gist']").click() #659
    time.sleep(1)
    set_text("//button[text() = 'Add new translation gist']/../div[1]//textarea", translation_en_01)
    time.sleep(1)    
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//button[text() = 'Add Translation']").click()
    set_text("//h4[text() = '" + translation_en_01 + "']/..//../div[1]/div[2]//textarea", translation_ru_01)
    time.sleep(1)
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//button[text() = 'Save']").click()
    time.sleep(1)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']")), 1)

def test_f5_verify_added_gists():
    #F5 and verify
    config.driver.refresh()
    time.sleep(5) #do not remove
    search_translation(translation_en_01)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']")), 1)

def test_edit_ru_translation():
    #edit ru value
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']").click()
    time.sleep(1) #do not remove
    set_text("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + "']", translation_ru_01 + updated)
    time.sleep(1)
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//button[text() = 'Save']").click()
    #F5 and verify
    config.driver.refresh()
    time.sleep(5)
    search_translation(translation_en_01)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_ru_01 + updated + "']")), 1)

def test_edit_en_translation():
    #edit ru value
    waitForXpath("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']").click()
    time.sleep(1)
    set_text("//h4[text() = '" + translation_en_01 + "']/..//textarea[text() = '" + translation_en_01 + "']", translation_en_01 + updated)
    time.sleep(1)
    waitForXpath("//h4[text() = '" + translation_en_01 + updated + "']/..//button[text() = 'Save']").click()
    #F5 and verify
    config.driver.refresh()
    search_translation(translation_en_01, True)
    time.sleep(5)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_en_01 + updated + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_ru_01 + updated + "']")), 1)

def test_delete_ru_translation():
    #delete ru
    waitForXpath("//textarea[text() = '" + translation_ru_01 + updated + "']/../..//button[contains(@class, 'lingvo-button-atom-delete')]").click() #556
    time.sleep(1)
    waitForXpath("//h4[text() = '" + translation_en_01 + updated + "']/..//button[text() = 'Save']").click()
    #F5 and verify
    config.driver.refresh()
    time.sleep(5)
    search_translation(translation_en_01)
    #verify en
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_en_01 + updated + "']")), 1)
    #verify rus
    assert_equal(len(get_elements("//h4[text() = '" + translation_en_01 + updated + "']/..//textarea[text() = '" + translation_ru_01 + updated + "']")), 0)

def test_translation_all():
    #open All
    waitForXpath("//div/a[text() = 'All']").click()
    #search with case-sensitive option ON
    search_translation(translation_gist_01) #727
    #verify gists found
    waitForXpath("//h4[contains(text(), '" + translation_gist_01_uppercase + "')]", 20)

    ### https://github.com/ispras/lingvodoc-react/issues/756
    search_translation(narym)
    # verify gists found
    waitForXpath("//h4[contains(text(), '" + narym + "')]", 20)
    ###

    #search with case-sensitive option OFF
    search_translation(translation_gist_01, True) #727
    #verify gists found
    waitForXpath("//h1[text() = 'No translations.']")
    #verify that we do not have add a new gist button in All tab
    assert_equal(len(get_elements("//button[text() = 'Add new translation gist']")), 0) #765
    assert_equal(len(get_elements("//h4[contains(text(), '" + translation_gist_01_uppercase + "')]")), 0)

def test_regular_expr_01_invalid():
    #open All
    waitForXpath("//div/a[text() = 'Perspective']").click()
    #search invalid
    search_translation(regexpr_01_invalid) #737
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
        time.sleep(1)
        set_text("//input[@placeholder = 'Search']", language, enter=True)
        set_text(f"//textarea[text() = '{language}']", language_renamed)
        waitForXpath("//button[text() = 'Save']").click()
        cdriver().get(server_url + '/dictionaries_all')
        time.sleep(1)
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
    time.sleep(1)
    buttons = get_elements("//div[@class = 'lingvo-translations-menu']//a")
    for btn in buttons:
        btn.click()
        time.sleep(1)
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
    del_rus = first_gist + \
        "//div[text() = 'Russian (Русский)']/../../following-sibling::div[@class = 'lingvo-atom-grid__delete']"

    def add_translation(translation):
        waitForXpath(first_gist + "//button[text() = 'Add Translation']").click()
        time.sleep(1)
        set_text(first_gist + "//textarea[not(text())]", translation)
        time.sleep(1)

    def del_translation(translation):
        waitForXpath(
            first_gist +
            f"//textarea[text() = '{translation}']/../following-sibling::div[@class = 'lingvo-atom-grid__delete']"
        ).click()
        time.sleep(1)

    # https://github.com/ispras/lingvodoc-react/issues/560
    cdriver().get(server_url + '/edit_translations')
    waitForXpath(svc_btn, before=1).click()
    time.sleep(1)
    #add new translation, delete russian translation and save
    add_translation(new_translation)
    waitForXpath(del_rus).click()
    waitForXpath(save, before=1).click()
    time.sleep(1)
    #check for amount of new translations
    refresh()
    waitForXpath(svc_btn, before=1).click()
    time.sleep(1)
    rus_fld = get_elements(first_gist + f"//textarea[text() = '{rus_translation}']")
    new_fld = get_elements(first_gist + f"//textarea[text() = '{new_translation}']")
    assert len(rus_fld) == 0, "Russian translation is not expected now"
    assert len(new_fld) == 1, "Not expected number of new translations"
    del_translation(new_translation)

    # https://github.com/ispras/lingvodoc-react/issues/658
    #add russian translation
    #save and delete russian translation
    add_translation(rus_translation)
    waitForXpath(save).click()
    del_translation(rus_translation)
    waitForXpath(save).click()
    time.sleep(1)
    #check and try to add russian translation again
    rus_fld = get_elements(first_gist + f"//textarea[text() = '{rus_translation}']")
    assert len(rus_fld) == 0, "Russian translation is not expected now"
    add_translation(rus_translation)
    waitForXpath(save).click()
    time.sleep(1)
    rus_fld = get_elements(first_gist + f"//textarea[text() = '{rus_translation}']")
    assert len(rus_fld) == 1, "Russian translation is expected now"
