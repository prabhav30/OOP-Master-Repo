from icontract import require, ensure, snapshot, invariant

# TODO: Add the contracts described in the handout.

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

for c in (0, 100, -40, -273.15):
    print(celsius_to_fahrenheit(c))
# celsius_to_fahrenheit(-300)
