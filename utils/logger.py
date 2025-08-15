#!/usr/bin/env python
# -*- coding: utf-8 -*-
import logging

from setting import logger_setting


def get_devices_logger(log_file,log_time_name):
    logger = logging.getLogger(__name__)
    if len(logger.handlers) == 0:
        logger.setLevel(level=logging.INFO)
        handler = logging.FileHandler('%s%s' % (log_file, log_time_name+logger_setting.LOGGER_FILE_NAME))
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s  %(message)s')
        handler.setFormatter(formatter)
        handler.encoding = 'utf-8'
        console = logging.StreamHandler()
        console.setLevel(logging.INFO)
        console.setFormatter(formatter)
        logger.addHandler(handler)
        logger.addHandler(console)
    return logger

