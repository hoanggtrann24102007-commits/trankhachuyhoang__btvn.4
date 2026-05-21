import random
lucky_number = random.randint(1, 9909)

x = 5
for i in range(x):
    z = int(input(f"Lượt đoán {i + 1} - Nhập số của bạn:    "))
    if(z == lucky_number):
        print("Chúc mừng! Bạn đã đoán chính xác mã số may mắn")
        break
    elif z < lucky_number:
        print(f"Gợi ý : Số của bạn nhỏ hơn mã số may mắn!")
    elif z > lucky_number:
        print(f"Gợi ý : Số của bạn lớn hơn mã số may mắn!")
print(f"Mã số may mắn là : {lucky_number}")