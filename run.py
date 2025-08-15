#!/usr/bin/env python
# -*- coding:utf-8 -*-
import os
import time
import sys
# import serial

files = ["AddMatterLightDevicesEVTest.py"]
# # while True:
# #     for m in range(0, 20000):
for f in files:
    print(os.system("python " + f))

# a=[[0,1],[2,3],[4,5]]
# for i in reversed(a):
#     print(i)
