# qwe.py
import pandas as pd

class DataProcessor:
    def __init__(self, csv_file):
        try:
            self.data = pd.read_csv(csv_file)
        except FileNotFoundError:
            print(f'Ошибка: Файл {csv_file} не найден')
            raise SystemExit()
        except pd.errors.EmptyDataError:
            print('Ошибка: Файл пустой')
            raise SystemExit()
        except Exception:
            print('Ошибка: Проблема с чтением файла')
            raise SystemExit()
        
        try:
            self.reference_data = pd.read_csv('var1.csv')
            current_columns = self.data.columns.to_list()
            reference_columns = self.reference_data.columns.to_list()
            
            if current_columns != reference_columns:
                raise TypeError("Несоответствие колонок")
                
        except TypeError:
            print('Ошибка: Несоответствие колонок')
        
        try:
            current_dtypes = str(self.data.dtypes)
            reference_dtypes = str(self.reference_data.dtypes)
            
            if current_dtypes != reference_dtypes:
                raise TypeError("Несоответствие типов данных")
            else:
                print('Проверка пройдена успешно')
                
        except TypeError:
            print(f'Ошибка: Несоответствие типов данных')
            print(f'Ожидалось: {reference_dtypes}')
            print(f'Получено: {current_dtypes}')


def main():
    csv_file = 'var1_lox.csv'            
    processor = DataProcessor(csv_file)

if __name__ == "__main__":
    main()