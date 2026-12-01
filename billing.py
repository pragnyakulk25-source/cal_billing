def calculate_bill(shoes, dress, phone, smartwatch, speaker):
    total=shoes+dress+phone+smartwatch+speaker
    return total
shoes_price=float(input("Enter price of shoes: "))
dress_price=float(input("Enter price of dress: "))
phone_price=float(input("Enter price of phone: "))                  
smartwatch_price=float(input("Enter price of smartwatch: "))
speaker_price=float(input("Enter price of speaker: "))  
total = calculate_bill(shoes_price, dress_price, phone_price, smartwatch_price, speaker_price)
print("Total Bill: ", total)