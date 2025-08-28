# polymorf.py
import pandas as pd

class DataFrameHandler:
    def __init__(self):
        self.dataframe = pd.read_csv('var3.csv')

    def divide_by_amount(self):
        self.filtered_min = self.dataframe[self.dataframe['Сумма операции'] <= 1000]
        self.filtered_max = self.dataframe[self.dataframe['Сумма операции'] > 1000]
        self.filtered_min.to_csv('df_min.csv', index=False)
        self.filtered_max.to_csv('df_max.csv', index=False) 

    def __invert__(self):
        self.no_duplicates = self.dataframe.drop_duplicates()
        original_count = len(self.dataframe)
        unique_count = len(self.no_duplicates)
        duplicates_count = original_count - unique_count
        print("Кол-во дубликатов - ", duplicates_count)
        self.no_duplicates.to_csv('df_no_duplicates.csv', index=False) 

    def __del__(self):
        print("Объект удален")

def main():
    data_handler = DataFrameHandler()
    data_handler.divide_by_amount()
    ~data_handler

if __name__ == "__main__":
    main()