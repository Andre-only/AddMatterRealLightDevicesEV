#!/usr/bin/env python
# -*- coding:utf-8 -*-
#MatterLight-自动化操作app——UI进行配网(断电后通电)
from base import do_base
import unittest
import time
import threading
import random
import inspect
import serial

class AddDevices(do_base.DoBase):
    # 返回driver设置
    def setup_init(self):
        self.control_in_time = 120  # 插座控制超时时长
        self.user_name="13590620582@139.com"#  andre.chen@quectel.com 13590620582
        self.word_pass="123456czH@@"#123456czH@@*
        self.name_mace='Extended Color Light'#app搜索显示的设备名称
        self.wifiword='123456789'  # 需连接的WiFi密码  123@#.Tfdjs 123456test
        self.all_and=False#代码执行结束标志
        self.open_hex='A0 01 01 A2'#继电器开命令
        self.close_hex = 'A0 01 00 A1'  # 继电器关命令
        self.JD_com_port='9'#继电器com口
        self.device_com='16'#模组log的com口
        self.check_order=False#模组日志线程进入对比日志的标志
        self.device_flag=False#模组此时是否处于配网状态
        self.app_del_device_falg=False#app成功解绑设备的标志
        self.delay_check=12#模组日志检查最长时间/秒
        self.controlEVNums =2#开始控制插座的标志
        self.file_name = '真实Matter灯-配网'  # Excel文件名称
        self.order_devices = {'配网': ['', 'get work state :1']}  # 模组打印的命令
        self.do_one = '配网'
        self.lists_run=['正常']#执行场景
        # self.lists_run = ['正常']
        # self.ser = serial.Serial(port='COM' + self.JD_com_port, baudrate=9600, timeout=0.5)
        # self.get_com_log(self.open_hex)#先打开继电器
        self.in_page_control_xpath = '//*[@resource-id="SocketsTopView2"]/android.view.View[2]/android.view.View[2]'  # 插座面板-已开启/已关闭文本显示定位

    def app_th_one(self):
        print(str(inspect.stack()[0][3]).center(80,'='))
        self.width, self.height = self.driver0.window_size()
        self.first_one_list = [
            [[self.check_things_app, (self.driver0, 0)],[self.check_things_yeshen,(self.driver01, '家居', 1)]],
            [[self.login_more],[self.check_control_open_close_two,(self.driver01, 1)]]]  # 初始化操作
        if self.first_one(self.first_one_list):
            time.sleep(5)
            self.check_order =True
            self.app_del_device_falg = True
            self.do_check_time=time.time()
            # start_wait_device_flag=time.time()
            # while True:
            #     if self.device_flag:
            #         break
            #     if time.time()-start_wait_device_flag>self.delay_check:
            #         print('设备没处于配网状态，结束运行')
            #         print(self.device_flag)
            #         self.all_and=True
            #         return
            # self.device_flag=False
            for aa in range(300):
                print(('------开始第'+str(aa+1)+'轮-----'))
                self.all_run_threah()
                if self.all_and:
                    break

    def all_run_threah(self):
        print(str(inspect.stack()[0][3]).center(80, '='))
        run_list=[self.add_threah]
        T_nums=[]
        for yeshen_th_one in run_list:
            t = threading.Thread(target=yeshen_th_one)
            T_nums.append(t)
        for t_num in range(len(T_nums)):
            T_nums[t_num].start()
        for t_num in range(len(T_nums)):
            T_nums[t_num].join()

    def add_threah(self):
        print(str(inspect.stack()[0][3]).center(80, '='))
        for run_one in self.lists_run:
            wait_time = random.randint(1, 300)
            print(f'==={run_one}===此时配网设备mac：{self.name_mace}')
            add_falg=self.add_flag_target(wait_time,run_one)
            if '异常' in add_falg:
                self.all_and = True
                return
            if '断电' in self.lists_run:
                if '成功' not in add_falg and '正常' in run_one:
                    while True:
                        last_falg=self.add_flag_target(wait_time,run_one)
                        if '成功' in last_falg:
                            break
        # self.all_and = True


    def add_flag_target(self,wait_time,run_one):
        print(str(inspect.stack()[0][3]).center(80, '='))
        add_falg = self.add_ble_devices(time.time(), str(wait_time), self.name_mace, run_one)
        try:
            print('add_ble_devices结果：' + add_falg)
            if '异常' in add_falg:
                print('添加设备异常--结束'.center(80, '='))
                for fnum in range(3):
                    self.control_nums()
                return '异常'
            elif '失败' in add_falg or '超时' in add_falg:
                for nn in range(2):
                    self.driver0.press('back')
                    time.sleep(2)
                for c_one in range(3):
                    self.control_nums()
                # time.sleep(5)
                # self.check_order = True
                # self.app_del_device_falg = True
                # self.do_check_time = time.time()
                # start_wait_device_flag = time.time()
                # while True:
                #     if self.device_flag:
                #         break
                #     if time.time() - start_wait_device_flag > self.delay_check:
                #         print('设备没处于配网状态，结束运行')
                #         print(self.device_flag)
                #         return '异常'
                # self.device_flag = False
            else:
                print('不需要操作')
            if not self.delete_devices(time.time()):
                print('删除设备失败，结束运行')
                self.all_and = True
                return '异常'

        except:
            return '异常'
        return add_falg

    def control_nums(self):
        print(str(inspect.stack()[0][3]).center(80,'='))
        cfalg = False
        if not self.d_control_some('已开启', '已关闭', self.driver01):
            if not self.d_control_some('已开启', '已关闭', self.driver01):
                return cfalg
        time.sleep(3)
        if not self.d_control_some('已关闭', '已开启', self.driver01):
            if not self.d_control_some('已关闭', '已开启', self.driver01):
                return cfalg
        cfalg = True
        return cfalg

if __name__ == '__main__':
    unittest.main()