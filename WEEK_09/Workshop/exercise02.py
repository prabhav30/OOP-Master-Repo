from icontract import require, ensure

@require(lambda celsius: celsius >= -273.15)
@ensure(lambda result: result >= -459.67 - 1e-9)
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


for c in (0, 100, -40, -273.15):
    print(celsius_to_fahrenheit(c))

