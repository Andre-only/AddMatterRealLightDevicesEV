#!/usr/bin/env python
# -*- coding:utf-8 -*-
#获取安卓APPLog

import os
import time
from datetime import date,timedelta
import threading
from setting import driver_setting

def run_get_app_log():
    #执行命令
    log_file = './applog'
    if not os.path.exists(log_file):
        print('文件夹不存在，需创建文件夹')
        os.makedirs(log_file)
    now_time=date.today().strftime("%Y%m%d")
    log_app_file=log_file +'/'+now_time+'.txt'
    if not os.path.exists(log_app_file):
        print(now_time+'.txt文件不存在，需创建文件')
        file_txt=open(log_app_file,'w')
        file_txt.close()
    print(os.system(f'adb -s  {driver_setting.udids[0]} logcat >{log_app_file}'))

def get_runOut():
    #主线程来控制子线程退出
    start_time=int(time.time())
    start_tomorrow = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")
    print(start_tomorrow)
    tomorrowArray = time.strptime(start_tomorrow, "%Y-%m-%d %H:%M:%S")
    tomorrowstamp = int(time.mktime(tomorrowArray))
    print(tomorrowstamp)
    num_sleep = tomorrowstamp - start_time
    print(num_sleep)
    time.sleep(num_sleep)

thread_list=[]
t1=threading.Thread(target=run_get_app_log)
t1.setDaemon(True)
thread_list.append(t1)
t2=threading.Thread(target=get_runOut)
thread_list.append(t2)
for T_one in thread_list:
    T_one.start()
t2.join()