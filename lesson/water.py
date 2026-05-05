class WaterTemperature:
    # °C = K - 273.15
    zero_celsius :float = 273.15
    # °F = (K × 9/5) - 459,67
    zero_fahrenheit :float = 459.67

    def __init__(self):
        self.__kelvin = 0

    @staticmethod
    def check_zero_kelvins_value(value :float):
        if value < 0:
            raise ValueError("The temperature in kelvin cannot be less than 0")

    # Getter
    @property
    def kelvin(self):
        return self.__kelvin

    # Setter
    @kelvin.setter
    def kelvin(self, value :float):
        self.__kelvin = value

    # Getter
    @property
    def celsius(self):
        return self.__kelvin - self.zero_celsius

    # Setter
    @celsius.setter
    def celsius(self, value :float):
        __kelvin = value + self.zero_celsius
        self.check_zero_kelvins_value(__kelvin)
        self.__kelvin = __kelvin

    # Calculate property from __kelvin attribute
    @property
    def fahrenheit(self):
        return self.__kelvin * 9 / 5 - self.zero_fahrenheit

    @fahrenheit.setter
    def fahrenheit(self, value :float):
        __kelvin = (value + self.zero_fahrenheit ) * 5 / 9
        self.check_zero_kelvins_value(__kelvin)
        self.__kelvin = __kelvin