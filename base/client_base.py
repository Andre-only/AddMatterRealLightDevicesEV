#!/usr/bin/python
# -*- coding: utf-8 -*-
import os,sys
sys.path.append('E:\\autoWork\\AddDevices\\venv\\Lib\\site-packages')
import time
import uiautomator2
from base.test_base import TestBase
import setting.driver_setting as driver_setting
import atx
import subprocess

class ClientBase(TestBase):

    # 开始测试前会调用，根据子类对象的setup_init()返回的 attribute 生成相应driver list
    def setUp(self):
        print(os.system(f'adb -s  {driver_setting.udids[0]} reboot'))
        # start_re=time.time()
        # while True:
        #     devices_list=str(os.system('adb devices'))
        #     print(type(devices_list))
        #     print(f'devices_list-{devices_list}')
        #     # if driver_setting.udids[0] in str(devices_list):
        #     if 'WK69FQDEYLMFRCUC' in str(devices_list):
        #         print(f'已连接上{driver_setting.udids[0]}')
        #         time.sleep(15)
        #         break
        #     if time.time() - start_re >60:
        #         break
        time.sleep(60)
        super().setUp()
        self.setup_init()
        self.driver0 = uiautomator2.connect(driver_setting.udids[0])
        self.driver0.healthcheck()
        self.driver01 = uiautomator2.connect(driver_setting.udids[1])
        self.driver01.healthcheck()
        ##连接手机,手机的udid放在driver首位
        self.driver1 = atx.connect(driver_setting.udids[0])##连接手机
        self.driver10 = atx.connect(driver_setting.udids[1])  ##连接手机
        # self.session = self.driver1.uiautomator.session(driver_setting.native_attr[0]['appPackage'], attach=True)
        # self.session1 = self.driver10.uiautomator.session(driver_setting.native_attr[1]['appPackage'], attach=True)


    def tearDown(self):
        # self.driver0.app_stop_all()
        super().tearDown()


    def open_uiautomator2(self):##初始化，手机开启uiautomator2服务器
        os.system("python3 -m uiautomator2 init --serial %s" %(driver_setting.udids[0]))

    def get_scrreen(self,s_driver,s_file,s_name):
        #手机截图
        file = s_file + '/' + s_name + str(int(time.time())) + '.png'
        s_driver.screenshot(file)
        return file

    def print_now(self,things):
        # 实时打印输出
        print(things)
        sys.stdout.flush()