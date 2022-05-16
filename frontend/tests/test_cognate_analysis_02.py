#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time # pylint: disable=unused-import
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *

ANALYSIS_TIMEOUT = 2000
COMPUTE_TIMEOUT = 50

#https://github.com/ispras/lingvodoc-react/issues/763
def test_select_all_dictionaries_option():
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/656/2/perspective/656/3/view")
    time.sleep(5)
    waiting_for_table_to_appear()
    open_tools(Cognate_analysis)
    wait_for_compute_results(ANALYSIS_TIMEOUT, COMPUTE_TIMEOUT)
    #verify results
    assert_equal(len(get_elements("//h3[contains(text(), 'Analysis results')]")), 1, "Analysis results should be found")
    