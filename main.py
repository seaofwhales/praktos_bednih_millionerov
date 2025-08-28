# main.py
import gang as animal_module

def main():
    # Создание и демонстрация объекта Animal
    animal = animal_module.Animal("Барсик", 3, "Кошка")
    animal.make_sound()
    animal.info()
    print()

    # Создание и демонстрация объекта Dog
    dog = animal_module.Dog("Рекс", 5, "Собака", "Овчарка")
    dog.make_sound()
    dog.info()
    print()

if __name__ == "__main__":
    main()