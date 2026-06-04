class WaterTemperature:
    """
    Class for translating water temperature between Kelvin, Celsius, and Fahrenheit.

    Attributes
    ----------
    zero_celsius : float
        The offset value to convert Kelvin to Celsius (273.15).
    zero_fahrenheit : float
        The offset value to convert Kelvin to Fahrenheit (459.67).
    """
    # °C = K - 273.15
    zero_celsius: float = 273.15
    # °F = (K × 9/5) - 459.67
    zero_fahrenheit: float = 459.67

    def __init__(self):
        """
        Initialize the WaterTemperature instance.

        The initial temperature is set to 0 Kelvin by default.
        """
        self.__kelvin: float = 0.0

    @staticmethod
    def check_zero_kelvins_value(value: float) -> None:
        """
        Check if the given Kelvin temperature value is valid (not less than 0).

        Parameters
        ----------
        value : float
            The temperature value in Kelvin to check.

        Raises
        ------
        ValueError
            If the temperature in Kelvin is less than 0.
        """
        if value < 0:
            raise ValueError("The temperature in kelvin cannot be less than 0")

    # Getter
    @property
    def kelvin(self) -> float:
        """
        Get the temperature in Kelvin.

        Returns
        -------
        float
            The current temperature value in Kelvin.
        """
        return self.__kelvin

    # Setter
    @kelvin.setter
    def kelvin(self, value: float) -> None:
        """
        Set the temperature in Kelvin.

        Parameters
        ----------
        value : float
            The temperature value to set in Kelvin.
        """
        self.__kelvin = value

    # Getter
    @property
    def celsius(self) -> float:
        """
        Get the temperature in Celsius.

        Returns
        -------
        float
            The current temperature value in Celsius.
        """
        return self.__kelvin - self.zero_celsius

    # Setter
    @celsius.setter
    def celsius(self, value: float) -> None:
        """
        Set the temperature in Celsius.

        Parameters
        ----------
        value : float
            The temperature value to set in Celsius.

        Raises
        ------
        ValueError
            If the resulting calculated Kelvin temperature is less than 0.
        """
        __kelvin = value + self.zero_celsius
        self.check_zero_kelvins_value(__kelvin)
        self.__kelvin = __kelvin

    # Calculate property from __kelvin attribute
    @property
    def fahrenheit(self) -> float:
        """
        Get the temperature in Fahrenheit.

        Returns
        -------
        float
            The current temperature value in Fahrenheit.
        """
        return self.__kelvin * 9 / 5 - self.zero_fahrenheit

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        """
        Set the temperature in Fahrenheit.

        Parameters
        ----------
        value : float
            The temperature value to set in Fahrenheit.

        Raises
        ------
        ValueError
            If the resulting calculated Kelvin temperature is less than 0.
        """
        __kelvin = (value + self.zero_fahrenheit) * 5 / 9
        self.check_zero_kelvins_value(__kelvin)
        self.__kelvin = __kelvin