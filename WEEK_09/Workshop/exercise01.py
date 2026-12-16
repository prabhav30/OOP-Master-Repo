import icontract

@icontract.require(
    lambda width, height:
        isinstance(width, (int, float))
        and isinstance(height, (int, float))
        and width > 0
        and height > 0
)
def rectangle_area(width, height):
    return width * height


print(rectangle_area(5, 4))    # 20
print(rectangle_area(2.5, 4))  # 10.0