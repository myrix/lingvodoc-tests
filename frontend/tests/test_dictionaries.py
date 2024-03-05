#!/usr/bin/env python
# -*- coding: utf-8 -*-

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
import sys, time
sys.path.append('./config')
import config
from config import *


def get_dictionary_ids(url):
    # get url like http://83.149.198.62/dictionary/2998/3361/perspective/2998/3362/view
    # return tuple [2998, 3361, 3362]
    # 3361 - looks like dictionary id
    # 3362 - looks like perspective id
    re_match = re.match('.*\/(\d+)\/[^\d]*\/(\d+)\/(\d+)[^\d]*$', url)
    if not re_match:
        return None
    return re_match.group(2), re_match.group(1), re_match.group(3)


def test_undo_remove_perspective():
    try_(undo_remove_perspective)


def check_entity_absence(entity_url):
    current_url = config.driver.current_url
    config.driver.get(entity_url)
    waitForXpath("//div[text() = 'This entity was deleted']", 20, before=1)
    config.driver.get(current_url)


def undo_remove_perspective():
    # https://github.com/ispras/lingvodoc-react/issues/240

    logout()
    login(admin, password)

    open_dictionaries()

    #
    # To undelete to be able to find e.g. when debugging tests:
    #
    # curl "https://$SERVER/api/graphql"
    #   --insecure
    #   -H "Content-Type: application/json"
    #   -H "Cookie: locale_id=2; auth_tkt=$TOKEN; client_id=$ID"
    #   --data-raw '{
    #     "variables": {"id": [2998, 3362]},
    #     "query":
    #       "mutation undeletePerspective($id: LingvodocID!) {
    #         undelete_perspective(id: $id) { triumph } }"}'
    #
    # Set $SERVER to the test server, $TOKEN and $ID to valid admin user authentication info.
    #
    # To use in a shell, join into a single line or add escaping backslashes at the end of the lines.
    #

    # for the curl command we need dictionary IDs. They can be taken from the 'Lexical Entries' url
    dictionary = "Dictionary of Central Krasnoslobodskoy dialect of the Moksha language (vil. New Sindorovo recorded from V. I. Grishun'a)"
    xpath = f"//div[text() = \"{dictionary}\"]/../../../..//span[text() = 'Lexical Entries']"

    # find URL of 'Lexical View' for this dictionary
    elt = wait_visible(xpath + "/../following-sibling::div/a[1]")
    url = elt.get_attribute('href')
    id1, _, id2 = get_dictionary_ids(url)

    # Removing Lexical Entries perspective.
    elt = wait_visible_click(xpath)
    wait_visible_click("//div[@class = 'menu transition visible']//div[text() = 'Remove perspective']")

    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    # wait until Lexical Entries disappear
    wait_invisible(elt)

    #verify that the removed perspective is not available by its url
    #https://github.com/ispras/lingvodoc-react/issues/242
    check_entity_absence(url)

    # run curl command
    params_json = {
        'variables': {'id': [id1, id2]},
        'query': 'mutation undelete($id: LingvodocID!) { undelete_perspective(id: $id) { triumph }}'}

    response = (
        post_json_check_moved(
            '/api/graphql',
            params_json,
            headers = {'Cookie': get_admin_header()}))

    config.driver.refresh()
    waitForXpath("//div[text() = \"" + dictionary + "\"]", 15)
    elts = get_elements(xpath)
    # check that deleted Lexical Entries have appeared
    assert_equal(len(elts), 1, 'The deleted perspective did not appear')


def test_undo_remove_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/240
    open_initial_page()
    open_dictionaries()

    #
    # To undelete to be able to find e.g. when debugging tests:
    #
    # curl "https://$SERVER/api/graphql"
    #   --insecure
    #   -H "Content-Type: application/json"
    #   -H "Cookie: locale_id=2; auth_tkt=$TOKEN; client_id=$ID"
    #   --data-raw '{
    #     "variables": {"id": [2998, 3361]},
    #     "query":
    #       "mutation undeleteDictionary($id: LingvodocID!) {
    #         undelete_dictionary(id: $id) { triumph } }"}'
    #
    # Set $SERVER to the test server, $TOKEN and $ID to valid admin user authentication info.
    #
    # To use in a shell, join into a single line or add escaping backslashes at the end of the lines.
    #

    dictionary = "Dictionary of Central Krasnoslobodskoy dialect of the Moksha language (vil. New Sindorovo recorded from V. I. Grishun'a)"
    # for the curl command we need dictionary IDs. They can be taken from the 'Lexical Entries' url
    xpath_dict = "//div[text() = \"" + dictionary + "\"]"
    # find URL of 'Lexical View' for this dictionary
    elt = get_element(xpath_dict + "/../../../../div[2]/div[1]//i[@class = 'lingvo-icon lingvo-icon_view']/..")
    url = elt.get_attribute('href')
    id1, id2, _ = get_dictionary_ids(url)
    # removing Dictionary
    elt = get_element(xpath_dict)
    elt.click()
    waitForXpath("//div[contains(@class, 'menu transition visible')]//div[text() = 'Remove dictionary']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    # wait until Dictionary disappear
    wait_invisible(elt)

    #verify that the removed dictionary is not available by its url
    #https://github.com/ispras/lingvodoc-react/issues/242
    check_entity_absence(url)

    # run curl command
    params_json = {
        'variables': {'id': [id1, id2]},
        'query': 'mutation undelete($id: LingvodocID!) { undelete_dictionary(id: $id) { triumph }}'}

    response = (
        post_json_check_moved(
            '/api/graphql',
            params_json,
            headers = {'Cookie': get_admin_header()}))

    config.driver.refresh()
    # check that deleted dictionary have appeared
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, xpath_dict)), 'The deleted dictionary did not appear')


#https://github.com/ispras/lingvodoc-react/issues/262
def test_sort_dictionary():
    dict_url = "/dictionary/657/3/perspective/657/4/edit"
    th_mask = "//table/thead/tr[1]/th"
    head_xpath = "//label[text() = 'Paradigm and contexts ']/.."
    sort_up = "//i[contains(@class, 'lingvo-icon lingvo-icon_sort_up')]"
    sort_down = "//i[contains(@class, 'lingvo-icon lingvo-icon_sort_down')]"

    #get number of sorting column
    config.driver.get(server_url + dict_url)
    waitForXpath("//div[contains(text(), 'Total items:')]", 30) #wait for table

    col_sum = len(get_elements(th_mask))
    col_num = [i+1 for i in range(col_sum) if get_element(f"{th_mask}[{i+1}]{head_xpath}")][0]
    col_btn = f"//table/tbody/tr/td[{col_num}]//button[contains(@class, 'lingvo-labeled-button')]"

    #sort_up
    waitForXpath(head_xpath + sort_up).click()
    waitForXpath("//a[@type = 'lastItem']").click()
    waitForXpath("//a[@type = 'prevItem']").click()
    col_txt = [button.text for button in get_elements(col_btn)]
    assert_equal(col_txt, sorted(col_txt), "Ascending sorting is not correct")

    #sort_down
    waitForXpath(head_xpath + sort_down).click()
    waitForXpath("//a[@type = 'firstItem']").click()
    col_txt = [button.text for button in get_elements(col_btn)]
    assert_equal(col_txt, sorted(col_txt, reverse=True), "Descending sorting is not correct")

#https://github.com/ispras/lingvodoc-react/issues/257
def test_click_paradigm_link():
    #after descending sorting
    waitForXpath("//button[contains(@class, 'lingvo-labeled-button') and starts-with(text(), 'Paradigm and contexts  (')]").click()
    waitForXpath("//a[starts-with(text(), 'Paradigms:')]", 20, before=2).click()
    waitForXpath("//div[@class = 'header' and text() = 'Paradigms']")

#https://github.com/ispras/lingvodoc-react/issues/146
def test_set_dict_years():
    cdriver().get(server_url + '/create_dictionary')
    waitForXpath("//div[text() = 'Dictionary names and metadata']", before=3).click()
    years_field = "//label[text() = 'Years']/.."
    years_value = generate_unique_name()
    #enter unique value
    waitForXpath(years_field + '//input').send_keys(years_value)
    waitForXpath(f"{years_field}//span[. = 'Add {years_value}']")
    waitForXpath(years_field + '//input').send_keys(Keys.ENTER)
    new_item = f"{years_field}//a[@value = '{years_value}' and text() = '{years_value}']"
    waitForXpath(new_item, before=1)
    #delete the new item and check that the new value is still in the list
    waitForXpath(new_item + "/i[@class = 'delete icon']").click()
    waitForXpath(f"{years_field}//span[@class = 'text' and text() = '{years_value}']", before=1)

#https://github.com/ispras/lingvodoc-react/issues/436
def test_dict_create_date():
    dict = "/dictionary/657/3/perspective/657/4/view"
    corp = "/dictionary/738/12392/perspective/738/12395/view"
    dd = "(//div[contains(@class, 'lingvo-dropdown-inline_perspective')])"
    pp = "//span[text() = 'Properties']"

    for item in dict, corp:
        cdriver().get(server_url + item)
        for sub in 'position() = (last() - 1)', 'position() = last()':

            # Can't click 'Properties' menu until table is loaded, dimmer is in the way.
            wait_visible("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 60)

            wait_visible_click(f'{dd}[{sub}]')
            wait_visible_click(f'{dd}[{sub}]{pp}')

            waitForXpath("//div[contains(@class, 'lingvo-modal2')]"
                         "//p[contains(text(), 'Created by')]"
                         "/following-sibling::p[contains(text(), 'Created at')]"
                         "/following-sibling::p[contains(text(), 'Last modified at')]")
            ### 822
            created = waitForXpath("//div[contains(@class, 'lingvo-modal2')]//p[contains(text(), 'Created at')]").text
            date = datetime.datetime.strptime(created, "Created at: %m/%d/%Y, %I:%M:%S %p")
            assert int(date.year) > 2015, f"{created} -- the date is not correct"
            ###
            close_dialog_x()

#https://github.com/ispras/lingvodoc-react/issues/431
def test_dicts_ordering():

    tree = [
        "/dictionaries_all?language=1632%2C6",
        "/corpora_all?language=1105%2C28"]

    lang = "(//ul[@class = 'language_tree']/li[contains(@class, 'node_lang')])[1]"
    dict = lang + "/ul/li[@class = 'node_dict']/div[contains(@class, 'lingvo-dropdown-inline_perspective')]"

    dd = "(//div[contains(@class, 'lingvo-dropdown-inline_perspective')])[position() = (last() - 1)]"
    pp = "//span[text() = 'Properties']"

    for tr in tree:

        cdriver().get(server_url + tr)
        waitForXpath(lang)

        num = len(wait_visibles(dict))
        step = max(1, num // 5)

        dates = []

        for i in range(1, 1 + step * 5, step):

            if i > 1:

                cdriver().get(server_url + tr)
                waitForXpath(lang)

            wait_for_successful_click(f"({dict})[{i}]")
            wait_for_successful_click(f"({dict})[{i}]/div[contains(@class, 'visible')]/a")

            wait_for_successful_click(dd)
            wait_for_successful_click(dd + pp)

            created = waitForXpath("//div[contains(@class, 'lingvo-modal2')]//p[contains(text(), 'Created at')]").text
            dates.append(datetime.datetime.strptime(created, "Created at: %m/%d/%Y, %I:%M:%S %p"))

        assert sorted(dates, reverse=True) == dates, "Dictionaries order is not from newest to older"

#https://github.com/ispras/lingvodoc-react/issues/127
def test_header_on_scrolling():
    cdriver().get(server_url + '/dictionary/2639/4263/perspective/2639/4267/edit')
    table = "//table[contains(@class, 'lingvo-perspective-table')]"
    btns = waitForXpath("//div[@class = 'lingvo-perspective-buttons']")
    head = waitForXpath(table + '/thead/tr/th')
    row_20 = waitForXpath(table + '/tbody/tr[20]')
    top_y = btns.rect['y'], head.rect['y']
    scroll_to(row_20)
    print(top_y, (btns.rect['y'], head.rect['y']))
    assert top_y == (btns.rect['y'], head.rect['y']), 'Top buttons and/or table head are moved on scrolling'

#https://github.com/ispras/lingvodoc-react/issues/905
def test_field_types():

    dd = "(//div[contains(@class, 'lingvo-dropdown-inline_perspective')])[position() = last()]"
    pp = "//span[text() = 'Properties']"
    menu = "//input[@class = 'search']/following-sibling::div"
    right_item = "//span[text() = 'Word (Text)']"

    # in import_csv
    cdriver().get(server_url + '/import_csv')
    waitForXpath(menu, before=1).click()
    waitForXpath(menu + '/..//span').click()  # click the first item
    waitForXpath("//div[@class = 'blob-columns']/button", before=1).click()
    waitForXpath("//button[text() = 'Keep']").click()
    waitForXpath("//button[text() = 'Next Step']").click()
    waitForXpath("//button[text() = 'Field Type']").click()
    waitForXpath("//button[text() = 'Word (Text)']")

    # in perspective's properties
    cdriver().get(server_url + '/dictionary/3648/5/perspective/3648/8/view')
    waitForXpath(dd, before=1).click()
    waitForXpath(dd + pp).click()
    waitForXpath(menu, before=1).click()
    waitForXpath(right_item)

    # add perspective for dictionary
    cdriver().get(server_url + '/create_dictionary')
    waitForXpath("//div[@class = 'ui four steps']//div[text() = 'Perspectives']", before=1).click()
    waitForXpath("//button[text() = 'Add perspective']").click()
    waitForXpath("//button[text() = 'Add new column']").click()
    waitForXpath(menu, before=1).click()
    waitForXpath(right_item)


#https://github.com/ispras/lingvodoc-react/issues/457
#https://github.com/ispras/lingvodoc-react/issues/823
def test_delete_results():

    dict1 = "/dictionary/334/3/perspective/334/4/edit"
    dict2 = "/dictionary/3648/5/perspective/3648/8/edit"
    dict3 = "/dictionary/5329/1/perspective/5329/2/edit"
    sound = "//i[contains(@class, 'lingvo-icon_play')]"
    image = "//i[contains(@class, 'lingvo-icon_image')]"
    markup = "//i[contains(@class, 'lingvo-icon_table2')]"
    del_btn = "../following-sibling::button/i[contains(@class, 'lingvo-icon_delete2')]"

    logout()
    login(admin)

    for (dict, data) in [
        (dict1, sound),
        (dict1, markup),
        (dict2, markup),
        (dict3, image)]:

        cdriver().get(server_url + dict)
        wait_visible("//div[starts-with(text(), 'Total items:')]", 60)

        items = get_elements(data)
        old_num = len(items)

        to_del = items[0].find_element(By.XPATH, del_btn)
        wait_clickable_click(to_del)

        click_button_in_dialog("Cancel", wait_to_close = True)

        assert len(get_elements(data)) == old_num, "Element must stay put after 'Cancel' press"

        wait_clickable_click(to_del)

        click_button_in_dialog("OK")
        wait_invisible(items[0])

        assert len(get_elements(data)) == old_num - 1, "Element must disappear after 'OK' press"


#https://github.com/ispras/lingvodoc-react/issues/433
def test_dictionary_perspective_mismatch():

    # HTTP / HTTPS agnostic.

    def f(url):
        return re.sub('^https?:', '', url)

    current_path = f(cdriver().current_url)

    right_url = server_url + '/dictionary/3782/1/perspective/3782/2/view'
    right_path = f(right_url)

    target_url = server_url + '/dictionary/3781/1/perspective/3782/2/view'
    target_path = f(target_url)

    cdriver().get(target_url)

    # Wait for when we are not where we started and were redirected from initial target.

    WebDriverWait(cdriver(), 5).until(
        lambda driver:
            f(driver.current_url) not in (current_path, target_path))

    current_path = f(cdriver().current_url)

    assert current_path == right_path, 'Redirect is incorrect'

    target_url = server_url + '/dictionary/3783/1/perspective/3782/2/view'
    target_path = f(target_url)

    cdriver().get(target_url)

    # Wait for change from current to target, then back to the redirect.

    WebDriverWait(cdriver(), 5).until(
        lambda driver: f(driver.current_url) != current_path)

    WebDriverWait(cdriver(), 5).until(
        lambda driver: f(driver.current_url) != target_path)

    current_path = f(cdriver().current_url)

    assert current_path == right_path, 'Redirect is incorrect'


#https://github.com/ispras/lingvodoc-react/issues/816
def test_dictionary_context():
    cdriver().get(server_url + '/dictionaries_all?all=&language=1574%2C272298')
    waitForXpath("//span[contains(text(), '110-словный список Сводеша для нурлатского говора')]", before=2).click()
    items = get_elements("//div[@class = 'menu transition visible']/a")
    assert len(items) == 2, "Two items are expected in the context menu"
