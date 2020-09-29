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


def test_authors_open():
    click_menu('Authors')
    text_to_verify = u'Проект выполняется при финансовой поддержке грантов'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = '" + text_to_verify + "']")))
    
def test_authors_grants():
    text_to_verify = u'Президента РФ МД -7005.2015.6 «Создание сравнительно-исторического диалектного аудиословаря уральских языков», 2015-2016 (рук. Ю.В. Норманская)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'РНФ № 15-18-00044 «Информационная система для описания малочисленных языков народов мира. Создание описаний алтайских и уральских языков России, находящихся на грани исчезновения», 2015-2017 (рук. В.М. Алпатов)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'РГНФ № 15-04-00361 «Первые памятники письменности на уральских и алтайских языках», 2015-2017 (рук. Ю.В. Норманская)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'РФФИ № 18-012-00119 «Создание интерактивного атласа по уральским языкам» 2018 (рук. Ю.В. Норманская)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'РНФ № 18-18-00501 «Создание электронного диалектологического атласа тюркских языков России» 2018-2020 (рук. А. В. Дыбо)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'Правительство РФ 2016-220-05-150 / 14.Y26.31.0014 «Языковое и этнокультурное разнообразие Южной Сибири в синхронии и диахронии: взаимодействие языков и культур» 2017-2019  (рук. А. В. Дыбо)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[text() = '" + text_to_verify + "']")))

def test_authors_participant_01():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Норманская Юлия Викторовна']")))
    href_to_verify = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Норманская Юлия Викторовна']/../.."))).get_attribute("href")
    assert_in("http://iling-ran.ru/main/scholars/normanskaya", href_to_verify)

