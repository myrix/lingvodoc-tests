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
import re

search_string_01 = 'ам'
search_string_02 = ['моч', 'два', 'тян', 'свет']

#https://github.com/ispras/lingvodoc-react/issues/742
def test_deselect_search_field():
    submenu('Tools', 'Search and map’s creating')
    waitForXpath("//h3[text() = 'Search']", 15)
    set_text("//input[@placeholder='Search string...']", search_string_01)
    #select Sub string
    waitForXpath("//div[text() = 'Full string']").click()
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Sub string']").click()
    waitForXpath("//button[text() = 'Search']", 8).click()
    waitForXpath("//div[contains(text(),'Found')]", 60)

#https://github.com/ispras/lingvodoc-react/issues/824
def tests_grammar_selection():
    waitForXpath("//div[contains(@class, 'additional-filter__button-group')]/button[text() = 'Grammar']").click()
    waitForXpath("//div[contains(@class, 'grammar-filter__buttons')]/button[text() = 'Uncheck all']", before=1).click()
    waitForXpath("//div[text() = 'Mood / Form']/..//label[. = 'affirmative']", before=1).click()
    waitForXpath("//div[contains(@class, 'additional-filter__modal')]//button[text() = 'Close']").click()
    waitForXpath("//div[contains(@class, 'additional-filter__info')]/button[text() = 'Show']").click()
    waitForXpath("//div[contains(.,'Grammar:')]//span[contains(.,'Mood / Form: affirmative')]")

#https://github.com/ispras/lingvodoc-react/issues/519
def test_complex_search():
    refresh()
    waitForXpath("//h3[text() = 'Search']", 15)

    for count, word in enumerate(search_string_02):
        #add new OR block
        if count>0:
            waitForXpath("//button[text() = 'Add OR block']").click()
        #select Word
        if count<2:
            waitForXpath("//div[text() = 'Field...']").click()
            waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Word']", before=1).click()
        set_text("(//input[@placeholder = 'Search string...'])[last()]", word)
        #select Sub string
        waitForXpath("//div[text() = 'Full string']").click()
        waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Sub string']", before=1).click()

    waitForXpath("//button[text() = 'Search']", 8, before=1).click()
    waitForXpath("//div[contains(text(),'Found')]", 60)

#https://github.com/ispras/lingvodoc-react/issues/395
def test_map_markers():
    config.driver.get(server_url + '/map_search')
    waitForXpath("//h3[text() = 'Search']", 15)

    #get first mapped results
    set_text("(//input[@placeholder = 'Search string...'])", '123')
    waitForXpath("//button[text() = 'Search']", 8, before=1).click()
    search1 = waitForXpath("//div[contains(text(),'Found')]", 60).text
    map1 = re.findall(r'\d+', search1)[1]

    #get second mapped results
    waitForXpath("//div[contains(@class, 'stackable')]/button[text() = '+']").click()
    set_text("(//input[@placeholder = 'Search string...'])", '321')
    waitForXpath("//button[text() = 'Search']", 8, before=1).click()
    search2 = waitForXpath("//div[contains(text(),'Found')]", 60).text
    map2 = re.findall(r'\d+', search2)[1]

    #generate link and click it
    waitForXpath("//button[text() = 'Get link to search results']").click()
    waitForXpath("//div[text() = 'Link to search results:']/a").click()
    waitForXpath("//h3[text() = 'Search']", 15)

    #count markers on the map
    markers = get_elements("//div[contains(@class, 'leaflet-marker-icon')]/span")
    assert_equal(len(markers), int(map1) + int(map2), "Search results do not match with markers on the map")


#https://github.com/ispras/lingvodoc-react/issues/392
def test_disable_map_markers():
    cdriver().get(server_url + '/map_search')
    waitForXpath("//h3[text() = 'Search']", 15)

    #set text for search
    set_text("(//input[@placeholder = 'Search string...'])", 'abc')
    #select 'Word' and 'Sub string'
    waitForXpath("//div[text() = 'Field...']").click()
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Word']", before=1).click()
    waitForXpath("//div[text() = 'Full string']").click()
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Sub string']", before=1).click()
    #click Search
    waitForXpath("//button[text() = 'Search']", 8, before=1).click()
    waitForXpath("//div[contains(text(),'Found')]", 60)

    # Get markers on the map and try to disable one.

    markers1 = get_elements("//div[contains(@class, 'leaflet-marker-icon')]/span")
    assert(len(markers1) > 0)

    markers1[0].click() #move focus to the marker
    marker_location = markers1[0].location

    ActionChains(cdriver()).context_click(markers1[0]).perform()

    to_disable = get_elements("//a[contains(@class, 'leaflet-contextmenu-item') and text() = 'Disable marker']")
    assert_equal(len(to_disable), 1) #check that the menu does not repeat
    to_disable[0].click()

    # Waiting until there is no longer marker there.

    def f(driver):

        for marker in get_elements("//div[contains(@class, 'leaflet-marker-icon')]/span"):

            location = marker.location

            if (marker_location['x'] == location['x'] and
                marker_location['y'] == location['y']):

                return False

        return True

    WebDriverWait(cdriver(), 5).until(f)

    markers2 = get_elements("//div[contains(@class, 'leaflet-marker-icon')]/span")
    assert_equal(len(markers1) - 1, len(markers2), "Marker has not disappeared after it was disabled")


#https://github.com/ispras/lingvodoc-react/issues/950
def test_memory_heapsize():
    import matplotlib.pyplot as plt

    config.driver.get(server_url + '/map_search')
    waitForXpath("//h3[text() = 'Search']", 15)
    # set text for search
    set_text("(//input[@placeholder = 'Search string...'])", 'мать')
    # select 'Sub string'
    waitForXpath("//div[text() = 'Full string']").click()
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Sub string']").click()
    waitForXpath("//label[text() =  'Export to XLSX']").click()

    mem = []
    mem.append(0)
    count = 100
    for i in range(count):
        # click Search
        waitForXpath("//button[text() = 'Search']").click()
        waitForXpath("//div[contains(@class, 'positive message')]/div[contains(text(),'Found')]", 120)
        heap_size = config.driver.execute_script("return window.performance.memory.usedJSHeapSize") / (1024 * 1024)
        mem.append(heap_size)
        print(f"{i+1}. Used JS heap size in MB: {heap_size :.2f}")

        #stage just after GC
        if (mem[i] - mem[i+1] > 100):
            print('>>> Invoked GC <<<') #set breakpoint here on debug

        # change field for next search
        waitForXpath("//div[contains(@class, 'search selection')]").click()
        waitForXpath(f"//div[@class = 'visible menu transition']/div[{(i % 5) + 1}]").click()

    plt.plot(range(count+1), mem)
    plt.xticks(range(0, count+1, 5))
    plt.xlabel("Search iterations")
    plt.ylabel("MB")
    plt.savefig('js_mem_timeline.png')
    plt.close()

#https://github.com/ispras/lingvodoc-react/issues/394
def test_map_search_colors():
    colors=[]
    for i in range(2):
        cdriver().get(server_url + '/map_search')
        plus = waitForXpath("//button[text() = '+']")
        for _ in range(5):
            plus.click()
        labels = get_elements("//div[contains(@class, 'searches-lables')]/a")
        colors.append([lbl.value_of_css_property('background-color') for lbl in labels])
        assert colors[i] == colors[i-1], "Map search colors order is not constant"

#https://github.com/ispras/lingvodoc-react/issues/122
def test_languages_search():
    word = "uralic"
    focus = "../../..//div[contains(@class, 'rst__rowSearchFocus')]//span"
    pages = ['/languages',
             '/create_dictionary',
             '/create_corpus']

    for page in pages:
        err_msg = f'[{page}] Something wrong with languages search functionality'

        cdriver().get(server_url + page)
        search = waitForXpath("//input[@placeholder = 'Search']", 30)
        search.send_keys(word)

        left = search.find_element(By.XPATH, "../../button/i[contains(@class, 'left')]")
        right = search.find_element(By.XPATH, "../../button/i[contains(@class, 'right')]")
        nth_from = search.find_element(By.XPATH, "../../span[starts-with(text(), '1 / ')]")
        focus1 = search.find_element(By.XPATH, focus).text
        assert left and right and nth_from and re.search(word, focus1, re.IGNORECASE), err_msg

        right.click()
        nth_from = search.find_element(By.XPATH, "../../span[starts-with(text(), '2 / ')]")
        focus2 = search.find_element(By.XPATH, focus).text
        assert nth_from and focus1 != focus2 and re.search(word, focus2, re.IGNORECASE), err_msg

        left.click()
        nth_from = search.find_element(By.XPATH, "../../span[starts-with(text(), '1 / ')]")
        focus3 = search.find_element(By.XPATH, focus).text
        assert nth_from and focus1 == focus3, err_msg

#https://github.com/ispras/lingvodoc-react/issues/940
def test_empty_search():
    def refresh_mode(mode):
        refresh()
        waitForXpath(f"//div[text() = 'OR/AND mode']/..//label[text() = '{mode}']", 10).click()

    srch_btn = "//button[text() = 'Search']"
    is_found = "//div[@class = 'ui positive message']/div[starts-with(text(), 'Found ')]"

    cdriver().get(server_url + '/map_search')

    for mode in 'OR', 'AND':

        # Empty field kind and search string
        refresh_mode(mode)
        waitForXpath(srch_btn).click()
        waitForXpath(is_found, 20, before=1)

        # Empty search string
        waitForXpath("//div[contains(@class, 'ui search selection')]/input").send_keys("Word", Keys.ENTER)
        waitForXpath(srch_btn).click()
        waitForXpath(is_found, 20, before=1)

        # Empty field kind
        waitForXpath("//div[contains(@class, 'ui search selection')]/i[contains(@class, 'icon clear')]").click()
        waitForXpath("//input[@placeholder = 'Search string...']").send_keys("мать")
        waitForXpath(srch_btn).click()
        waitForXpath(is_found, 20, before=1)

        # Choose 'Sub string' or 'Regexp'
        refresh_mode(mode)
        for case in 'Sub string', 'Regexp':
            waitForXpath("//div[contains(@class, 'ui compact selection')]").click()
            waitForXpath(f"//span[text() = '{case}']").click()
            search = get_element(srch_btn)
            assert not search, f"[{mode} mode] Empty {case} must be the cause to hide 'Search' button"

        # No blocks
        waitForXpath("//button[contains(@class, 'delete-and')]").click()
        waitForXpath(srch_btn).click()
        waitForXpath(is_found, 20, before=1)

        # Empty single block
        refresh_mode(mode)
        waitForXpath("//div[contains(@class, 'group-fields-adaptive')]//i[@class = 'delete icon']").click()
        search = get_element(srch_btn)
        assert not search, f"[{mode} mode] Empty single main block must be the cause to hide 'Search' button"

        # Empty second block
        waitForXpath(f"//button[text() = 'Add {mode} block']").click()
        search = get_element(srch_btn)
        assert not search, f"[{mode} mode] Empty second main block must be the cause to hide 'Search' button"

#https://github.com/ispras/lingvodoc-react/issues/415
def test_ignore_diacritics():
    srch_btn = "//button[text() = 'Search']"
    fnd_xpth = "//div[@class = 'ui positive message']/div[starts-with(text(), 'Found ')]"

    cdriver().get(server_url + '/map_search')
    waitForXpath("//div[contains(@class, 'ui search selection')]/input").send_keys("Word", Keys.ENTER)
    waitForXpath("//input[@placeholder = 'Search string...']").send_keys("cek")
    waitForXpath("//div[contains(@class, 'ui compact selection')]").click()
    waitForXpath("//span[text() = 'Sub string']").click()

    ign_dcr = get_element("//label[text() = 'Ignore diacritics']/preceding-sibling::input")
    ign_dcr_chbx = get_element("//label[text() = 'Ignore diacritics']/..")

    for mode in 'OR', 'AND':
        waitForXpath(f"//div[text() = 'OR/AND mode']/..//label[text() = '{mode}']", 10).click()
        for (is_ign_dcr, is_found) in (False, False), (True, True):
            if not is_ign_dcr and ign_dcr.is_selected(): ign_dcr_chbx.click()
            if is_ign_dcr and not ign_dcr.is_selected(): ign_dcr_chbx.click()
            waitForXpath(srch_btn, before=1).click()
            fnd_text = waitForXpath(fnd_xpth, 20).text
            assert bool(re.search('[1-9]', fnd_text)) is is_found,\
                f"[{mode} mode] Found some entries but would not or vice versa"

#https://github.com/ispras/lingvodoc-react/issues/972
def test_tabs_multistring():
    cdriver().get(server_url + '/map_search')
    plus = waitForXpath("//button[text() = '+']", before=2)
    frame = get_element("//div[contains(@class, 'lingvo-map-search-menu')]")
    frame_end = frame.rect['x'] + frame.rect['width']
    for num in range(1,26):
        plus.click()
        new_tab = frame.find_element(By.XPATH, f"./a[{num}]")
        #print(new_tab.rect['x'] + new_tab.rect['width'], frame_end)
        assert new_tab.rect['x'] + new_tab.rect['width'] < frame_end, "Search tab gets out of bounds"

#https://github.com/ispras/lingvodoc-react/issues/931
def test_result_updating():
    cdriver().get(server_url + '/map_search')
    for word,is_found in [('ромашка',True),
                          ('ромашки',False),
                          ('ромашка',True)]:
        maps_search(word)
        result = waitForXpath("//div[starts-with(text(), 'Found')]", 15)
        tree = get_elements("//span[@class = 'rst__rowTitle']")
        assert bool(re.search('[1-9]', result.text)) is is_found and \
               bool(tree) is is_found, "Search result is not updated immediately"
