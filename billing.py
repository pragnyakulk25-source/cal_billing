
def calculate_bill(shoes_price, smartphone_price, smartwatch_price, dress_price, bluetooth_price):
    total = (
        shoes_price
        + smartphone_price
        + smartwatch_price
        + dress_price
        + bluetooth_price
    )
    return total


if __name__ == "__main__":
    shoes_price = float(input("Enter price of shoes: "))
    smartphone_price = float(input("Enter price of smartphone: "))
    smartwatch_price = float(input("Enter price of smartwatch: "))
    dress_price = float(input("Enter price of dress: "))
    bluetooth_price = float(input("Enter price of bluetooth: "))

    total = calculate_bill(
        shoes_price,
        smartphone_price,
        smartwatch_price,
        dress_price,
        bluetooth_price
    )

    print("Total bill:", total)
