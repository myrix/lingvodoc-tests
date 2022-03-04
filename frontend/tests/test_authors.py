#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time # pylint: disable=unused-import
from nose.tools import *
sys.path.append('./config')
import config # pylint: disable=unused-import
from config import *


def test_authors_open():
    click_menu('Lingvodoc creators')
    text_to_verify = 'Lingvodoc creators'
    waitForXpath("//h2[text() = '" + text_to_verify + "']", 15)

def test_authors_participant_01():
    waitForXpath("//div[@class = 'header' and text() = 'Normanskaya Julia Viktorovna']")
    href_to_verify = waitForXpath("//div[@class = 'header' and text() = 'Normanskaya Julia Viktorovna']/../..").get_attribute("href")
    assert_in("http://iling-ran.ru/main/scholars/normanskaya", href_to_verify)

#TBD: verify links, verify contacts
