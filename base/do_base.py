#!/usr/bin/env python
# -*- coding:utf-8 -*-
#自动化操作app——UI进行配网
import sys
from base import client_base
from setting import driver_setting
import time
import threading
import random
from utils.Writer_Excel import writeXlsx
import inspect

class DoBase(client_base.ClientBase):
    def test_all(self):
        print(str(inspect.stack()[0][3]).center(80, '='))
        T_nums=[]
        t = threading.Thread(target=self.app_one)
        T_nums.append(t)
        for t_num in range(len(T_nums)):
            T_nums[t_num].start()
        for t_num in range(len(T_nums)):
            T_nums[t_num].join()

    def app_one(self):
        print(str(inspect.stack()[0][3]).center(80, '='))
        T_nums = []
        app_one_list=[[self.app_th_one]]
        # app_one_list = [[self.app_th_one]]
        for app_one_list_one in app_one_list:
            if len(app_one_list_one)>1:
                t1 = threading.Thread(target=app_one_list_one[0], args=app_one_list_one[1])#读取模组打印日志
                t1.setDaemon(True)
            else:
                t1 = threading.Thread(target=app_one_list_one[0])
            T_nums.append(t1)
        # t = threading.Thread(target=self.app_th_one)
        # T_nums.append(t)
        for t_num in range(len(T_nums)):
            T_nums[t_num].start()



    def first_one(self,first_list):
        print(str(inspect.stack()[0][3]).center(80,'='))
        flag = False
        if self.yeshen_th(first_list[0]):
            if self.yeshen_two(first_list[1]):
                flag = True
        return flag

    def yeshen_th(self,yeshen_th_list):
        # 控制线程
        print(str(inspect.stack()[0][3]).center(80,'='))
        self.check_flag = []
        T_nums = []
        flag = False
        for yeshen_th_one in yeshen_th_list:
            t = threading.Thread(target=yeshen_th_one[0], args=yeshen_th_one[1])#首页
            T_nums.append(t)
        for t_num in range(len(T_nums)):
            T_nums[t_num].start()
        for t_num in range(len(T_nums)):
            T_nums[t_num].join()
        if len(self.check_flag) == len(yeshen_th_list):
            flag = True
        return flag

    def check_things_app(self,app_driver,app_num):
        #清理手机后台应用，指定APP运行是否正常
        print(str(inspect.stack()[0][3]).center(80,'='))
        check_flag = '成功'
        while True:
            try:
                app_driver.press('home')
                time.sleep(2)
                app_driver.press('recent')
                time.sleep(2)
                clear_xpath='//*[@resource-id="com.oppo.launcher:id/overview_panel"]/android.widget.FrameLayout[2]/android.view.View[1]'
                clear_list=app_driver.xpath(clear_xpath).all()
                print(clear_list)
                clear_nums=len(clear_list)
                print(clear_nums)
                if clear_nums != 0:
                    app_driver(resourceId='com.oppo.launcher:id/clear_all_panel').click()#com.huawei.android.launcher:id/clear_all_recents_image_button  com.hihonor.android.launcher:id/clearbox
                else:
                    print(f"此时后台无运行应用{app_num}")
                    app_driver.press('back')
                    break
                # time.sleep(2)
                # break
            except:
                print(f"此时后台异常{app_num}")
                app_start_first = time.time()
                while True:
                    try:
                        app_driver.press('back')
                        time.sleep(2)
                        app_driver(text='仅充电').click()
                        print('——————已点击-仅充电按钮————')
                    except:
                        if time.time() - app_start_first > 5:
                            print('——————不出现确定按钮————')
                            break
                return
        app_driver.app_start(driver_setting.native_attr[app_num]['appPackage'])
        app_start = time.time()
        while True:
            try:
                app_driver.press('back')
                time.sleep(2)
                logined_nums,logining_nums=self.get_login_target(app_driver)
                if logined_nums == 1 or logining_nums == 1:
                    print(f"{app_num}app正常启动，继续运行:")
                    break
            except:
                if time.time() - app_start > 60:
                    print(f"{app_num}app启动超过10s，结束运行")
                    check_flag = '失败'
                    app_start_first = time.time()
                    while True:
                        try:
                            app_driver.press('back')
                            time.sleep(2)
                            app_driver(text='仅充电').click()
                            print(f'——{app_num}————已点击-仅充电按钮————')
                        except:
                            if time.time() - app_start_first > 5:
                                print(f'———{app_num}———不出现确定按钮————')
                                break
                    break
        if check_flag != '失败':
            self.check_flag.append(check_flag)

    def get_login_target(self,app_driver):
        #获取APP是否正常打开
        print(str(inspect.stack()[0][3]).center(80, '='))
        logined_xpath = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/txt_device_list_name"]'
        logined_list = app_driver.xpath(logined_xpath).all()
        print(logined_list)
        logined_nums = len(logined_list)
        print(logined_nums)
        logining_xpath = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/tvWel"]'
        logining_list = app_driver.xpath(logining_xpath).all()
        print(logining_list)
        logining_nums = len(logining_list)
        print(logining_nums)
        return logined_nums,logining_nums

    def yeshen_two(self,yeshen_two_list):
        #控制线程
        print(str(inspect.stack()[0][3]).center(80,'='))
        self.check_two = []
        T_nums = []
        flag = False
        for yeshen_two_list_one in yeshen_two_list:
            if len(yeshen_two_list_one) >1:
                t2 = threading.Thread(target=yeshen_two_list_one[0],args=yeshen_two_list_one[1])
            else:
                t2 = threading.Thread(target=yeshen_two_list_one[0])
            T_nums.append(t2)
        for t_num in range(len(T_nums)):
            T_nums[t_num].start()
        for t_num in range(len(T_nums)):
            T_nums[t_num].join()
        if len(self.check_two) == len(yeshen_two_list):
            flag = True
        return flag

    def login_more(self):
        #登录APP
        print(str(inspect.stack()[0][3]).center(80,'='))
        user_name = self.user_name
        t_name='设备列表'
        flag = True
        time.sleep(1)
        try:
            logined_nums, logining_nums = self.get_login_target(self.driver0)
            if logined_nums == 0 and logining_nums == 1:
                now_name=self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/btLogin"]').get_text()
                print(now_name)
                if now_name in "登 录":
                    self.driver0(text='密码').clear_text()
                    time.sleep(2)
                    self.driver0(text='密码').send_keys(self.word_pass)
                    print('已输入密码')
                    time.sleep(2)
                    self.driver0(text='请输入账号').clear_text()
                    time.sleep(2)
                    self.driver0(text='请输入账号').send_keys(user_name)
                    print(user_name)
                    self.driver0(text="密码登录").click()
                    time.sleep(2)
                    self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/ivArgee"]').click()#勾选协议
                    time.sleep(2)
                    self.driver0(text="登 录").click()
                start_time = time.time()
                print('已点击登录')
                while True:
                    try:
                        self.driver0(text=t_name).click()#首页
                        print('登录成功1')
                        break
                    except:
                        if time.time() - start_time > 20:
                            print('登录失败')
                            break
        except:
            pass
        start_time = time.time()
        while True:
            try:
                self.driver0(text=t_name).click()
                print('登录成功2')
                break
            except:
                if time.time() - start_time > 20:
                    print('登录失败')
                    flag = False
                    break
        if flag:
            if self.delete_devices(time.time()):
                self.check_two.append('成功')

    def add_ble_devices(self,one_time,add_wait_time,add_mac,run_one):
        print(str(inspect.stack()[0][3]).center(80,'='))
        # APP蓝牙配网
        wifi_word=self.wifiword#需连接的WiFi密码
        add_time=-1
        add_falg_one = '异常'
        remark =''
        do_name='APP蓝牙配网设备'
        add_falg_name = 'fail'
        start_time_s=one_time
        num_i=0
        self.AppAddTimeOutClick(self.driver0)
        if time.time()-one_time > 250:
            print('提前判断add_ble_devices超时250秒，结束循环'.center(70,'+'))
            return add_falg_one
        while True:
            try:
                self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/img_more"]').click()  # 点击右上角添加按钮
                self.driver0(text='扫码添加').click()
                self.driver0(resourceId=''+driver_setting.native_attr[0].get('appPackage')+':id/img_album').click()#相册
                self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/recycler"]/android.widget.RelativeLayout[2]/android.widget.TextView[1]').click()#勾选照片
                time.sleep(1)
                self.driver0(text='已完成').click()
                time.sleep(1)
                break
            except:
                if time.time()- start_time_s>60:
                    return False
        start_time=start_time_s
        while True:
            try:
                self.driver0(text=add_mac).click()
                # time.sleep(1)
                num_text=self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/tv_search_tip"]').get_text()
                num=int(num_text[4:5])#已扫描到2个设备
                for num_i in range(num):
                    d_name = self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/rv_devices"]/android.view.ViewGroup['+ str(num_i+1)+']/android.widget.TextView[1]').get_text()
                    print(d_name)
                    if add_mac in d_name:
                        self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/rv_devices"]/android.view.ViewGroup[' + str(num_i + 1) + ']/android.widget.ImageView[2]').click()
                        break
                self.driver0(resourceId=''+driver_setting.native_attr[0].get('appPackage')+':id/et_wifi_pwd').clear_text()
                time.sleep(2)
                self.driver0(resourceId=''+driver_setting.native_attr[0].get('appPackage')+':id/et_wifi_pwd').click()
                time.sleep(2)
                self.driver0(resourceId=''+driver_setting.native_attr[0].get('appPackage')+':id/et_wifi_pwd').send_keys(wifi_word)
                wifi_name=self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/et_wifi_name"]').get_text()
                time.sleep(1)
                print('wifi名称：'+wifi_name+',wifi密码：'+wifi_word)
                self.driver0(text='下一步').click()
                print('开始绑定设备'.center(60,'='))
                if '断电' in run_one:
                    print('开始断电计时开始')
                    self.sleep_num = random.randint(15, 25)
                    print(f'配网过程中等待-{self.sleep_num}秒后断电再通电')
                    time.sleep(self.sleep_num)
                    self.control_nums()
                start_time_add=time.time()
                while True:
                    try:
                        self.AppAddTimeOutClick(self.driver0)
                        TextView_xpath='//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/rv_devices"]/android.view.ViewGroup[' + str(num_i + 1) + ']/android.widget.TextView'
                        TextView_nums=len(self.driver0.xpath(TextView_xpath).all())
                        logined_xpath = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/txt_device_list_name"]'
                        logined_list = self.driver0.xpath(logined_xpath).all()
                        logined_nums = len(logined_list)
                        if TextView_nums == 2 or TextView_nums == 3:
                            add_now_flag=self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/rv_devices"]/android.view.ViewGroup[' + str(num_i + 1) + ']/android.widget.TextView['+str(TextView_nums)+']').get_text()
                            print(add_now_flag)
                            if '添加成功' in add_now_flag:
                                add_time=round(time.time()-start_time_add,3)
                                print(add_time)
                                self.driver0(text='完成').click()
                                time.sleep(2)
                                self.driver0(text='完成').click()
                                start_time_add_name=time.time()
                                while True:
                                    try:#获取设备名称
                                        new_DName=self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/tv_device_name"]').get_text()
                                        # if devices_name in new_DName:
                                        if add_mac in new_DName:
                                            print('----已找到new——devices----')
                                            online_name=self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/tv_device_status"]').get_text()
                                            print(online_name)
                                            if '上线' in online_name:
                                                print('设备已绑定成功')
                                                add_falg_one ='成功'
                                                break
                                            elif time.time() - start_time_add_name > 15:
                                                if '离线' in online_name:
                                                    print('设备离线状态')
                                                    add_falg_one = '失败（离线）'
                                                    break
                                            else:
                                                if time.time()-start_time_add_name>100:
                                                    print('设备在线状态异常')
                                                    break
                                        else:
                                            if time.time() - start_time_add_name > 100:
                                                print('设备名称没找到')
                                                break
                                    except:
                                        if time.time()-start_time_add_name>100:
                                            print('设备绑定失败')
                                            break
                            elif '绑定超时' in add_now_flag:
                                add_falg_one = '失败'
                                print('设备配网失败')
                                add_falg_name = '绑定超时'
                                break
                            elif '蓝牙连接失败' in add_now_flag:
                                add_falg_one = '蓝牙连接失败'
                                print('蓝牙连接失败')
                                add_falg_name = '蓝牙连接失败'
                                break
                            elif '重试' in add_now_flag:
                                add_falg_one = '重试'
                                print('重试')
                                add_falg_name = '重试'
                                time.sleep(3)
                                add_now_flag = self.driver0.xpath(
                                    '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/rv_devices"]/android.view.ViewGroup[' + str(
                                        num_i + 1) + ']/android.widget.TextView[2]').get_text()
                                add_falg_one = add_now_flag
                                print(add_now_flag)
                                add_falg_name = add_now_flag
                                break
                            elif '配网失败' in add_now_flag:
                                add_falg_one = '配网失败'
                                print('配网失败')
                                add_falg_name = '配网失败'
                                break
                            else:
                                add_falg_one = add_now_flag
                                print(add_now_flag)
                                add_falg_name = add_now_flag
                            break
                        else:
                            if logined_nums == 1:
                                print('app已处于首页界面')
                                add_falg_one = '配网失败(app已处于首页)'
                                print('配网失败(app已处于首页)')
                                add_falg_name = '配网失败(app已处于首页)'
                                break
                            if time.time() - start_time_add > 60:
                                print('没找到app页面配网相关文字')
                                self.all_and = True
                                break
                    except:
                        if time.time()-start_time_add >70:
                            print('----配网流程操作超时200秒---结束----')
                            self.all_and = True
                            break
                do_time = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(start_time_add))
            except:
                self.driver0.press('back')
                if time.time() -start_time > 250:
                    print('没找到配网设备---250秒--')
                    self.all_and = True
                    break
                time.sleep(2)
                print('再次进入add_ble_devices'.center(100,'='))
                for fnum in range(3):
                    self.control_nums()
                return self.add_ble_devices(one_time,add_wait_time,add_mac,run_one)
            if '成功' in add_falg_one:
                add_falg_name='pass'
            else:
                remark=self.get_scrreen(self.driver0,"./测试设备截图","设备配网fail")
                self.driver0.press('back')
                if '离线' in add_falg_one:
                    add_falg_name = 'fail(离线)'
            if '异常' in add_falg_one:
                return add_falg_one
            if '断电' in run_one:
                add_wait_time=self.sleep_num
            else:
                add_wait_time =0
            datas = [do_name, do_time,add_wait_time ,add_time, f'{add_falg_name}（{run_one}）',remark]
            writeXlsx(datas,'APP蓝牙配网设备'+add_mac.split(':')[-1],self.file_name)
            if '离线' in add_falg_one:
                # time.sleep(240)
                time.sleep(20)
            return add_falg_one

    def AppAddTimeOutClick(self,app_driver):
        #点击添加设备搜索超时弹窗
        # print(str(inspect.stack()[0][3]).center(80, '='))
        TimeOut_APP_xpath = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/yes"] '  # 搜索超时，未发现设备-APP页面判断
        TimeOut_APP_list = app_driver.xpath(TimeOut_APP_xpath).all()
        TimeOut_APP_nums = len(TimeOut_APP_list)
        if TimeOut_APP_nums == 1:
            app_driver.xpath(TimeOut_APP_xpath).click()

    def delete_devices(self,one_time):
        print(str(inspect.stack()[0][3]).center(80,'='))
        start_one_time=one_time
        while True:
            try:
                self.driver0(text='设备列表').click()
                del_xpath_thing='//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/swipe_recycler_view"]/android.view.ViewGroup'
                del_TextView_list=self.driver0.xpath(del_xpath_thing).all()
                del_TextView_nums=len(del_TextView_list)
                print(del_TextView_list)
                print(del_TextView_nums)
                del_xpath_Nothing = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/device_list_empty"]'
                del_Nothing_list = self.driver0.xpath(del_xpath_Nothing).all()
                del_Nothing_nums = len(del_Nothing_list)
                print(del_Nothing_list)
                print(del_Nothing_nums)
                if del_TextView_nums == 0 and del_Nothing_nums == 1:
                    try:
                        self.driver0(text='添加设备').click()
                        print('设备删除成功')
                        self.driver0(resourceId=''+driver_setting.native_attr[0].get('appPackage')+':id/iv_quit').click()
                        self.reset_wifi_flag = True
                        self.check_order = True
                        self.app_del_device_falg = True
                        self.do_check_time = time.time()
                        # start_wait_device_flag = time.time()
                        # while True:
                        #     if self.device_flag:
                        #         break
                        #     if time.time() - start_wait_device_flag > self.delay_check:
                        #         for c_one in range(3):
                        #             self.control_nums()
                        #         time.sleep(5)
                        #         self.check_order = True
                        #         self.app_del_device_falg = True
                        #         self.do_check_time = time.time()
                        #         start_wait_device_flag = time.time()
                        #         while True:
                        #             if self.device_flag:
                        #                 self.device_flag = False
                        #                 return True
                        #             if time.time() - start_wait_device_flag > self.delay_check:
                        #                 break
                        #         print('设备没处于配网状态，结束运行')
                        #         print(self.device_flag)
                        #         return False
                        # self.device_flag = False
                        return True
                    except:
                        if time.time() - start_one_time > 150:
                            print('设备删除失败')
                            self.all_and = True
                            return False
                else:
                    self.driver0(text='设备列表').click()
                    if not self.click_fisrt_me(self.driver0):
                        return False
                    self.driver0.xpath('//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/tv_device_name"]').long_click()
                    time.sleep(2)
                    self.driver0.swipe(0.831*self.width, 0.916*self.height, 0.831*self.width, 0.916*self.height)#点击删除
                    self.driver0(text='确定').click()
                    time.sleep(3)
                    self.driver0(text='设备列表').click()
                    if not self.click_fisrt_me(self.driver0):
                        return False
            except:
                self.click_fisrt_me(self.driver0)
                if time.time() - start_one_time > 150:
                    return False

    def click_fisrt_me(self,app_driver):
        #坐标点击首页、我的
        print(str(inspect.stack()[0][3]).center(80, '='))
        app_driver.swipe(0.831*self.width, 0.978*self.height, 0.831*self.width, 0.978*self.height)  # 点击我的
        time.sleep(1)
        app_driver.swipe(0.163*self.width, 0.978*self.height, 0.163*self.width, 0.978*self.height)  # 点击首页
        time.sleep(1)
        start_wait_time = time.time()
        while True:
            first_page_xpath = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/txt_device_list_name"]'
            first_page_num = len(app_driver.xpath(first_page_xpath).all())
            me_page_xpath = '//*[@resource-id="'+driver_setting.native_attr[0].get('appPackage')+':id/iv_system_set"]'
            me_page_num = len(app_driver.xpath(me_page_xpath).all())
            if first_page_num == 0 and me_page_num == 1:
                app_driver.swipe(0.163 * self.width, 0.978 * self.height, 0.163 * self.width,
                                 0.978 * self.height)  # 点击首页
                time.sleep(1)
            elif first_page_num == 1 and me_page_num == 0:
                return True
            elif time.time() - start_wait_time > 60:
                return False

    def d_control_some(self,target_text,distarget_text,c_driver):
        #控制插座开/关
        self.print_now(str(inspect.stack()[0][3]).center(80,'='))
        flag = True
        start_time = time.time()
        while True:
            try:
                text_name = c_driver.xpath(self.in_page_control_xpath).get_text()
                self.print_now(text_name)
                if text_name == distarget_text:
                    flag = False
                    break
                else:
                    if text_name == target_text:
                        time.sleep(2)
                        c_driver.xpath(
                            '//*[@resource-id="SocketsTopView2"]/android.view.View[2]/android.view.View[1]').click()#插座面板-开关按钮定位
                        while time.time() - start_time < 15:
                            try:
                                text_name_next = c_driver.xpath(self.in_page_control_xpath).get_text()
                                self.print_now(text_name_next)
                                if text_name_next == distarget_text:
                                    break
                                else:
                                    if time.time() - start_time > 20:
                                        flag = False
                                        break
                            except:
                                if time.time() - start_time > 20:
                                    flag = False
                                    break
                        break
            except:
                if time.time() - start_time > 20:
                    flag = False
                    break
        self.print_now(flag)
        return flag

    def check_things_yeshen(self,app_driver,name,app_num):
        #清理夜神模拟器后台应用，指定APP运行是否正常
        self.print_now(str(inspect.stack()[0][3]).center(80,'='))
        check_flag = '成功'
        # app_start_first = time.time()
        while True:
            try:
                app_driver.press('home')
                time.sleep(2)
                # app_driver(resourceId='com.android.systemui:id/recent_apps').click()
                app_driver.press('recent')
                time.sleep(2)
                clear_xpath = '//*[@resource-id="com.android.systemui:id/button"]'
                clear_list = app_driver.xpath(clear_xpath).all()
                self.print_now(clear_list)
                clear_nums = len(clear_list)
                self.print_now(clear_nums)
                if clear_nums != 0:
                    app_driver(resourceId='com.android.systemui:id/dismiss_task').click()
                else:
                    self.print_now(f"此时后台无运行应用{app_num}")
                    app_driver.press('back')
                    break
            except:
                self.print_now(f"此时后台运行异常{app_num}")
                return
        if app_num ==0:
            app_driver.app_start('com.huawei.smarthome')
        else:
            app_driver.press('home')
            time.sleep(2)
            app_driver(text='智慧生活').click()
        app_start = time.time()
        while True:
            try:
                time.sleep(2)
                app_driver(text=name).click()
                self.print_now(str(app_num)+"app正常启动，继续运行")
                break
            except:
                if time.time() - app_start > 60:
                    self.print_now(str(app_num)+"app启动超过10s，结束运行")
                    check_flag = '失败'
                    break
        if check_flag != '失败':
            self.check_flag.append(check_flag)

    def check_control_open_close_two(self,t_driver,d_nums):
        #检查华为插座开/关
        self.print_now(str(inspect.stack()[0][3]).center(80,'='))
        open_flag = True
        try:
            t_driver(text='家居').click()
            start_time = time.time()
            while time.time() - start_time < self.control_in_time:
                try:
                    page_in_xpath='//*[@resource-id="com.huawei.smarthome:id/smarthome_devices_1_listitem_name"]'#APP首页的插座卡片定位
                    page_in_list=t_driver.xpath(page_in_xpath).all()
                    self.print_now(page_in_list)
                    page_in_nums=len(page_in_list)
                    if page_in_nums != 0:
                        first_page_list=t_driver.xpath(page_in_xpath).all()
                        first_page_nums=len(first_page_list)
                        in_control_page_list=t_driver.xpath(self.in_page_control_xpath).all()
                        in_control_page_nums=len(in_control_page_list)
                        if first_page_nums == 1 and in_control_page_nums == 0:
                            t_driver.xpath(page_in_xpath).long_click()
                        elif first_page_nums == 0 and in_control_page_nums == 1:
                            t_driver.xpath(self.in_page_control_xpath).click()
                            self.print_now('已进入插座页面')
                            break
                    else:
                        try:
                            t_driver.xpath(self.in_page_control_xpath).click()
                            self.print_now('已进入插座页面')
                            break
                        except:
                            continue
                except:
                    continue
        except:
            pass
        start_time = time.time()
        while True:
            try:
                text_name = t_driver.xpath(self.in_page_control_xpath).get_text()
                self.print_now(text_name)
                if text_name == '已开启':
                    self.print_now('插座已开启')
                    break
                elif text_name == '已关闭':
                    time.sleep(1)
                    t_driver.xpath(
                        '//*[@resource-id="SocketsTopView2"]/android.view.View[2]/android.view.View[1]').click()
                    while time.time() - start_time < self.control_in_time:
                        time.sleep(1)
                        try:
                            text_name = t_driver.xpath(self.in_page_control_xpath).get_text()
                            self.print_now(text_name)
                            if text_name == '已开启':
                                self.print_now('插座已开启')
                                break
                            else:
                                if time.time() - start_time > self.control_in_time:
                                    self.print_now('插座开启失败')
                                    t_driver.press('back')
                                    open_flag = False
                                    break
                        except:
                            pass
            except:
                if time.time() - start_time > self.control_in_time:
                    t_driver.press('back')
                    open_flag = False
                    break
        self.print_now(open_flag)
        self.print_now('----d_nums---'+ str(d_nums) + '-完成----')
        if open_flag:
            self.check_two.append('成功')