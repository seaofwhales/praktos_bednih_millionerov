# summoper.py
import pandas as pd

class SumOperation:
    def __init__(self, data_file): 
        self.data_file = data_file
        self.df = pd.read_csv(data_file)
       
    def __neg__(self):
        return self.df.drop_duplicates()  
    
    def process_data(self):
        # Удаляем дубликаты с помощью перегруженного оператора
        self.df = -self

        # Разделяем данные по сумме cash-back
        self.df1 = self.df[self.df['Сумма cash-back'] <= 1000.00]    
        self.df2 = self.df[self.df['Сумма cash-back'] > 1000.00]  

        # Вычисляем количество удаленных строк
        removed_rows = 100001 - (len(self.df1) + len(self.df2))
        print('Количество удаленных строк: ', removed_rows)
        
        # Сохраняем результаты в CSV файлы
        self.df1.to_csv('df1.csv', index=False)
        self.df2.to_csv('df2.csv', index=False)
        
    def __del__(self):
        print('Объект удален')

def main():
    data_processor = SumOperation('var3.csv')
    data_processor.process_data()

if __name__ == '__main__':
    main()