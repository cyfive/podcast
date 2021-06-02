#import os, glob
import yaml
#import datetime
#from os.path import join, getsize
#for root, dirs, files in os.walk('./test_data/*.yaml'):
#    print(root)
#    print(dirs)
#    print(files)

#for dir_entry in glob.glob('./test_data/items/*.yaml'):
#   print(dir_entry)

yaml_text='''
test_01: string
test_02: 1
test_03: 2020-01-25T11:12:00.00+03:00
'''

yml = yaml.safe_load(yaml_text)
for key, value in yml.items():
    var_type = type(value)
    print(f"{key}:{value} type: {var_type}")
