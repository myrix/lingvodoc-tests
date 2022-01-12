# -*- coding: utf-8 -*- 
import json, os

portal_locale = os.environ.get("PORTAL_LOCALE")
if portal_locale != None:
    locale = portal_locale
else:
    locale="en"

portal_locale_path = os.environ.get("PORTAL_LOCALE_PATH")
if portal_locale_path != None:
    locale_path = portal_locale_path
else:
    locale_path = './config/'

context_json = open(locale_path + locale + '.json').read()
locale_array = json.loads(context_json)

#Additional variables
if locale == "ru":
    Start_typing_language_name = 'Start typing language name'
    Cancel = 'Закрыть'
    Lexical_entries = 'Lexical Entries'
    Cognate_analysis = 'Cognate analysis'
    Cognate_suggestions = 'Cognate suggestions'
    Cognate_multi_lang_analysis = 'Cognate multi-language analysis'
    Cognate_multi_language_suggestions = 'Cognate multi-language suggestions'
    Cognate_multi_lang_reconstruction = 'Cognate multi-language reconstruction'
    Phonemic_analysis = 'Phonemic analysis'
    Valency = 'Valency'
    Search = 'Поиск'
    Browse = 'Обзор...'
    Upload = 'Загрузить'
    Saving_dictionary = 'Saving dictionary task is launched. Please check out tasks for details.'
    Dictionaries = 'Словари'
    Languages_databases = 'Языковые базы данных'
    Support = 'Поддержка'
    RFBR_14_06_00271 = 'Построение виртуальн­ой лаборатории для надёжного хранения и распределённой обраб­отки данных исчезающ­их языков 2014-2016 '
    RF_MD_7005_2015_6 = 'Президента РФ МД -7005.2015.6 «Создание сравнительно-исторического диалектного аудиословаря уральских языков», 2015-2016 (рук. Ю.В. Норманская)'
    RSF_15_18_00044 = 'РНФ № 15-18-00044 «Информационная система для описания малочисленных языков народов мира. Создание описаний алтайских и уральских языков России, находящихся на грани исчезновения», 2015-2017 (рук. В.М. Алпатов)'
    RFH_15_04_00361 = 'РГНФ № 15-04-00361 «Первые памятники письменности на уральских и алтайских языках», 2015-2017 (рук. Ю.В. Норманская)'
    RFBR_18_012_00119 = 'РФФИ № 18-012-00119 «Создание интерактивного атласа по уральским языкам» 2018 (рук. Ю.В. Норманская)'
    RSF_18_18_00501 = 'РНФ № 18-18-00501 «Создание электронного диалектологического атласа тюркских языков России» 2018-2020 (рук. А. В. Дыбо)'
    Gov_2016_220_05_150 = 'Правительство РФ 2016-220-05-150 / 14.Y26.31.0014 «Языковое и этнокультурное разнообразие Южной Сибири в синхронии и диахронии: взаимодействие языков и культур» 2017-2019  (рук. А. В. Дыбо)'
else:
    Start_typing_language_name = 'Начните вводить название языка'
    Cancel = 'Cancel'
    Lexical_entries = 'Lexical Entries'
    Cognate_analysis = 'Cognate analysis'
    Cognate_suggestions = 'Cognate suggestions'
    Cognate_multi_lang_analysis = 'Cognate multi-language analysis'
    Cognate_multi_language_suggestions = 'Cognate multi-language suggestions'    
    Cognate_multi_lang_reconstruction = 'Cognate multi-language reconstruction'
    Phonemic_analysis = 'Phonemic analysis'
    Valency = 'Valency'
    Search = 'Search'
    Browse = 'Browse...'
    Upload = 'Upload'
    Saving_dictionary = 'Saving dictionary task is launched. Please check out tasks for details.'
    Dictionaries = 'Dictionaries'
    Languages_databases = 'Languages databases'
    Support = 'Support'
    Phonology = 'Phonology'
    Phonological_statistical_distance = 'Phonological statistical distance'
    RFBR_14_06_00271 = 'Development of a virtual computational laboratory for management and processing data for endangered languages 2014-2016'
    RF_MD_7005_2015_6 = '(President of the Russian Federation МД -7005.2015.6) The project of the historical-comparative dictionary of the Uralic languages 2015-2016'
    RSF_15_18_00044 = '(RSF 15-18-00044) Information system for description of minority languages of the world. Development of descriptions for endangered Altaic and Uralic languages of Russia (V. M. Alpatov) 2015-2017'
    RSF_17_18_01649 = '(RSF 17-18-01649) Dynamics of language contacts in the Circumpolar region (O. Khanina) 2017-2021'
    RFH_15_04_00361 = '(RFH 15-04-00361) Undescribed first manuscripts in Uralic and Altaic languages (J. Normanskaja) 2015-2017'
    RFBR_18_012_00119 = '(RFBR 18-012-00119) Interactive atlas of the Uralic languages (J. Normanskaja) 2018-2018'
    RSF_18_18_00501 = '(RSF 18-18-00501) Digital Dialectologic Atlas of Turkic languages in Russia (A. Dybo) 2018-2020'
    Gov_2016_220_05_150 = '(Government of the Russian Federation 2016-220-05-150 / 14.Y26.31.0014) Language and ethno-cultural variability of Southern Siberia in synchrony and diachrony: language and culture interaction (A. Dybo) 2017-2019'
    RSF_20_18_00403 = '(RSF 20-18-00403) Digital description of the dialects of the Uralic languages based on the analysis of big data (J. Normanskaja) 2020-2022'
    