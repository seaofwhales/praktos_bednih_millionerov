import pandas as pd

class DataValidator:
    def __init__(self, file_path):
        self.file_path = file_path
        try:
            self.data = pd.read_csv(file_path)
        except Exception as e:
            print(e.__class__.__name__)
        else:
            self.validate_file(file_path)
        
    def validate_file(self, file_path):
        try:
            data = pd.read_csv(file_path)
            
            # Ожидаемые названия колонок
            expected_columns = [
                'Участники гражданского оборота', 'Тип операции', 'Сумма операции', 
                'Вид расчета', 'Место оплаты', 'Терминал оплаты', 'Дата оплаты', 
                'Время оплаты', 'Результат операции', 'Cash-back', 'Сумма cash-back'
            ]
            
            actual_columns = data.columns.to_list()
            
            # Проверка количества колонок
            if len(actual_columns) != 11:
                print(f"Ожидалось столбцов: 11\nПолучено столбцов: {len(actual_columns)}")
                raise ValueError
            
            # Проверка названий колонок
            if expected_columns != actual_columns:
                print("Названия столбцов не совпадают с ожидаемыми.") 
                print("Ожидалось:", expected_columns)
                print("Получено:", actual_columns)
                raise ValueError
            
            # Проверка типов данных
            reference_types = pd.read_csv("type.csv")
            expected_types = reference_types.dtypes.to_list()
            actual_types = data.dtypes.to_list()
            
            for i in range(len(expected_types)):
                if expected_types[i] != actual_types[i]:
                    print(f"Несовпадение типов данных в столбце {i+1}")
                    print(f"Ожидалось: {expected_types[i]}")
                    print(f"Получено: {actual_types[i]}")
                    raise TypeError
                    
        except (ValueError, TypeError):
            pass
        except Exception as e:
            print(e.__class__.__name__) 
        else:
            print("Проверка файла прошла успешно!")
        
    def __del__(self):
        pass

# Создание экземпляра класса для проверки
validator = DataValidator("var11.csv")