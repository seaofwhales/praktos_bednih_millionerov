# main.py
from capsule import BigMacStats

def main():
    analyzer = BigMacStats('BigmacPrice.csv')
    analyzer.preprocess_data()
    analyzer.histogram()

if __name__ == '__main__':
    main()