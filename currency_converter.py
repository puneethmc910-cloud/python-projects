import requests

class CurrencyConverter:
    def __init__(self):
        self.currencies = {
            '1': 'USD', '2': 'EUR', '3': 'GBP', '4': 'JPY', '5': 'CAD',
            '6': 'AUD', '7': 'CHF', '8': 'CNY', '9': 'INR', '10': 'SGD',
            '11': 'NZD', '12': 'MXN', '13': 'BRL', '14': 'RUB', '15': 'ZAR'
        }
    
    def show_currencies(self):
        print("\nAvailable Currencies:")
        for key, value in self.currencies.items():
            print(f"{key}. {value}")
    
    def convert_currency(self, amount, from_curr, to_curr):
        url = f"https://api.exchangerate.host/latest?base={from_curr}"
        
        try:
            response = requests.get(url)
            data = response.json()
            
            if data['success']:
                rate = data['rates'][to_curr]
                converted_amount = amount * rate
                return converted_amount, rate
            else:
                return None, None
                
        except Exception as e:
            print(f"Error: {e}")
            return None, None
    
    def run(self):
        print("💰 Currency Converter")
        
        while True:
            self.show_currencies()
            
            try:
                amount = float(input("\nEnter amount to convert: "))
                
                from_choice = input("Enter FROM currency number: ")
                to_choice = input("Enter TO currency number: ")
                
                if from_choice in self.currencies and to_choice in self.currencies:
                    from_curr = self.currencies[from_choice]
                    to_curr = self.currencies[to_choice]
                    
                    result, rate = self.convert_currency(amount, from_curr, to_curr)
                    
                    if result:
                        print(f"\n💱 Conversion Result:")
                        print(f"{amount} {from_curr} = {result:.2f} {to_curr}")
                        print(f"Exchange Rate: 1 {from_curr} = {rate:.4f} {to_curr}")
                    else:
                        print("Conversion failed. Please try again.")
                
                else:
                    print("Invalid currency selection!")
                
                # Ask to continue
                again = input("\nConvert another? (y/n): ").lower()
                if again not in ['y', 'yes']:
                    print("Thank you for using Currency Converter!")
                    break
                    
            except ValueError:
                print("Please enter a valid number!")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break

# Run the converter
if __name__ == "__main__":
    converter = CurrencyConverter()
    converter.run()