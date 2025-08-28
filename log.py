# log.py
import os
import datetime
import pandas as pd

user = os.getlogin()

def get_current_date():
    return datetime.datetime.now().strftime('%d.%m.%Y')

def get_current_time():
    return datetime.datetime.now().strftime('%H:%M:%S.%f')

def logging(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        func_name = func.__name__
        
        if os.path.isfile('log.csv'):
            file_df = pd.read_csv('log.csv')
            data = {
                "id": [len(file_df)],
                "pc_username": [user],
                "function_name": [func_name],
                "Date": [get_current_date()],
                "Time": [get_current_time()]
            }
            df = pd.DataFrame(data)
            df.to_csv('log.csv', mode='a', index=False, header=False)
        else:
            data = {
                "id": [0],
                "pc_username": [user],
                "function_name": [func_name],
                "Date": [get_current_date()],
                "Time": [get_current_time()]
            }
            df = pd.DataFrame(data)
            df.to_csv('log.csv', index=False)
            
        return result
    return wrapper