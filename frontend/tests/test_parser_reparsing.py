#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, os, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *


parser_name = 'Парсер коми-зырянского языка Т.Архангельского'
msg_in_task = '(2/2) Reparsing of file Куратова Вӧр гормӧг.odt finished'
href_01 = 'Куратова Вӧр гормӧг.odt'

word_01 = 'овнытӧ' #db has been changed red -> green
word_02 = 'корсьлы' #green


def enter_data(label, data):
    input_field = waitForXpath("//label[text() = '" + label + "']/..//input")
    input_field.clear()
    input_field.send_keys(data)

#Testing https://github.com/ispras/lingvodoc-react/issues/620

def test_open_komi_corpus():
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/3428/6/perspective/3428/9/edit")
    time.sleep(8) #do not remove
    #verify odt file is present
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[contains(@class, 'lingvo-icon_table2')]")

def test_remove_from_markup():
    #click table icon to open text markup dialog
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[contains(@class, 'lingvo-icon_table2')]").click()
    time.sleep(1)
    #word
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified' and text() = '" + word_02 + "']")
    #click word_01
    waitForXpath("//div[@id = 'markup-content']//p//span[text() = '" + word_01 + "']").click()
    #verify word becomes selected
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified selected' and text() = '" + word_01 + "']")
    #verify button appears
    waitForXpath("//button[text()='Add variant']")
    waitForXpath("//div[@class='actions']//button[contains(text(), 'Remove from markup')]").click()
    time.sleep(1)
    #confirm removing from markup by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    time.sleep(1)
    assert_equal(len(get_elements("//div[@id = 'markup-content']//p//span[@class = 'verified selected' and text() = '" + word_01 + "']")), 0, "Word should be not be selected")
    #click Save in markup dialog
    click_button_in_dialog("Save")
    time.sleep(3) #do not remove
    #click Close in markup dialog
    click_button_in_dialog("Close")
    time.sleep(2) #do not remove
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[contains(@class, 'lingvo-icon_refresh')]")

def test_redo_parser_execution():
    #reparsing
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[contains(@class, 'lingvo-icon_refresh')]").click()
    click_button_in_dialog("OK")
    #open tasks and verify reparsing file completed
    click_tasks_button()
    time.sleep(1) #do not remove
    waitForXpath("//div[@class='pushable']//div[text() = '" + msg_in_task + "']", 400)
    #https://github.com/ispras/lingvodoc-react/issues/670
    waitForXpath("//button[not(contains(@class, 'disabled')) and text() = 'Clear completed']", before=1)

def test_delete_tasks():
    #reparsing
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[contains(@class, 'lingvo-icon_refresh')]").click()
    click_button_in_dialog("OK")
    #delete the task before it finished
    #https://github.com/ispras/lingvodoc-react/issues/652
    waitForXpath("//div[@class='pushable']//div[contains(text(),'Reparsing entity')]/../button[contains(@class,'lingvo-task__delete')]").click()
    time.sleep(2) #do not remove

def test_verify_redo():
    waitForXpath("//li//a[contains(@href, '" + href_01 + "')]/../../ul//button[text() = '" + parser_name + "']/..//button//i[contains(@class, 'lingvo-icon_table2')]").click()
    #verify initial state
    waitForXpath("//div[@id = 'markup-content']//p//span[@class = 'verified' and text() = '" + word_02 + "']")
    close_dialog_x()

def upload_and_apply_parser(corpus_url, parser_file, parser_name):
    table_xpath = "//table[contains(@class, 'lingvo-perspective-table')]"
    thead_xpath = "/thead/tr/th"
    tcell_xpath = "/tbody/tr/td"
    cell = ""

    # open the corpus
    config.driver.get(server_url + corpus_url)
    waitForXpath(table_xpath, 20, before=1)

    # in table get the needed cell with '+' icon
    num_cols = len(get_elements(table_xpath + thead_xpath))
    for i in range(num_cols):
        if get_element(f"{table_xpath}{thead_xpath}[{i+1}]//label[text() = 'Markup']"):
            cell = f"{table_xpath}{tcell_xpath}[{i+1}]"
            break

    waitForXpath(f"{cell}//button/i[contains(@class, 'lingvo-icon_plus')]").click()
    waitForXpath(f"{cell}//input[@type = 'file']", before=1).send_keys(os.getcwd() + "/files/" + parser_file)
    waitForXpath(f"({cell}//button/i[contains(@class, 'lingvo-icon_power')])[last()]", before=1).click()
    modal = "//div[contains(@class, 'lingvo-modal2')]"
    waitForXpath(f"{modal}//div[text() = 'Select parser']").click()
    waitForXpath(f"{modal}//span[text() = '{parser_name}']").click()
    waitForXpath(f"{modal}//button[text() = 'Execute']").click()
    waitForXpath(f"{modal}//button[text() = 'Close']").click()
    # wait for the task successfully finished
    click_tasks_button()
    waitForXpath("(//div[@class = 'lingvo-task'])[1]//div[contains(@class, 'lingvo-task__label_success')]", 60, before=1)
    waitForXpath("//button[not(contains(@class, 'disabled')) and text() = 'Clear completed']", before=1).click()
    # delete the uploaded parser
    waitForXpath(f"({cell}//button/i[contains(@class, 'lingvo-icon_delete2')])[last()]", before=1).click()
    click_button_in_dialog("OK")

def test_upload_and_apply_parser_yakut():
    # https://github.com/ispras/lingvodoc-react/issues/901
    # test Yakut parser
    upload_and_apply_parser(
        corpus_url="/dictionary/4416/4/perspective/4416/8/edit",
        parser_file="кэпсээн, 2 угуу.odt",
        parser_name="Парсер якутского языка Apertium (моноязыковой)",
    )

def test_upload_and_apply_parser_komi():
    # https://github.com/ispras/lingvodoc-react/issues/930
    # test Komi parser
    upload_and_apply_parser(
        corpus_url="/dictionary/3428/6/perspective/3428/9/edit",
        parser_file="Данилов Г. Гурт пумын.odt",
        parser_name="Парсер коми-зырянского языка Т.Архангельского",
    )

def test_update_valency_data():
    # https://github.com/ispras/lingvodoc-react/issues/904
    # the test before (test_upload_and_apply_parser) gives new changes for refresh
    # it should be run first
    input_text = "Uralic › Permian › Komi › Komi-Zyryan › Corpus of Standard Komi › Литературный коми"
    persp_block = "//div[text() = 'Perspective']/.."
    input_field = "/div[@role = 'combobox']/input[@class = 'search']"
    update_button = "//button[text() = 'Update valency data']"

    time.sleep(1)
    config.driver.get(server_url + "/valency")
    waitForXpath(persp_block + input_field, 20, before=2).send_keys(input_text, Keys.ENTER)
    waitForXpath(persp_block + update_button, before=2).click()
    waitForXpathDisappear(persp_block + "//span[text() = 'Updating valency data...']", timeout=60)
    # check that there is no error
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=5)
