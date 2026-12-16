from icontract import require, ensure, snapshot, invariant

# TODO: Add the contracts described in the handout.

def rectangle_area(width, height):
    return width * height

print(rectangle_area(5, 4))
print(rectangle_area(2.5, 4))
# Run invalid tests individually:
# rectangle_area(-5, 4)
# rectangle_area(5, 0)
# rectangle_area("5", 4)
