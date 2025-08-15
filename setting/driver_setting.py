#!/usr/bin/env python
# -*- coding: utf-8 -*-
# driver attribute 配置的地方
# adb devices
##下面的命令是用来获取activity activities
# adb shell dumpsys activity activities >d:\log.txt
udids = [##默认把udid放在首位，client_base.py已经写了。
    'OF6LMFYHWK6XWGOR',  # owner华为 Q9TNW19923001500 A2LV6R1C03004863
    # 'Q9TNW19923001500',
    '127.0.0.1:62025',  # 灯带夜神模拟器1
    '127.0.0.1:62028',  # 夜神模拟器
    '127.0.0.1:62026' # 夜神模拟器1
]
# 新命令默认等待时间
newCommandTimeout = 3600

native_attr = [
    {
        'appPackage': 'com.quectel.ioe',#APP
        'appActivity': '',
        'unicodeKeyboard': 'True',
        "product": "App",
        "deviceName": "Android",
        'platformName': 'Android',
        "newCommandTimeout": newCommandTimeout,
        "udid": udids[0],
        "noReset": "True",
    },
{
        'appPackage': 'com.huawei.smarthome',#APP
        'appActivity': '',
        'unicodeKeyboard': 'True',
        "product": "App",
        "deviceName": "Android",
        'platformName': 'Android',
        "newCommandTimeout": newCommandTimeout,
        "udid": udids[1],
        "noReset": "True",
    },
]