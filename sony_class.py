# sony_class.py
import pandas as pd
import matplotlib.pyplot as plt
from decorat import decorator

class SonyUsersDiagram:
    @decorator
    def __init__(self):
        self.df_countries = pd.read_csv(
            'playstation_players.csv', 
            index_col=False, 
            names=['playerid', 'nickname', 'country'], 
            low_memory=False
        )
    
    @decorator
    def __calculate_countries(self):
        countries_counts = self.df_countries['country'].value_counts()
        return countries_counts.to_dict()

    @decorator
    def __split_dict(self):
        countries_dict = self.__calculate_countries()
        countries = list(countries_dict.keys())
        users = list(countries_dict.values())
        return countries, users

    @decorator
    def diagram(self):
        countries, users_amount = self.__split_dict()
        plt.figure(figsize=(10, 8))
        plt.pie(users_amount, labels=countries, autopct='%1.1f%%')
        plt.title('Распределение пользователей PlayStation по странам')
        plt.axis('equal')
        plt.show()

    def __del__(self):
        print('Объект удален')