# looping kita gunakan untuk mengulang elemen yang dalam collection

buah = ["apel", "jeruk", "mangga"]
for item in buah:
    print(item)

buah = ["apel", "jeruk", "mangga"]

for item in buah:
    if item == "apel":
        print("kamu adalah apel")

numbers = [1,2,3,4,5,6]
for number in numbers:
    if number % 2 ==0:
        print(number,"kamu adalah angka genap")
    else:
        print(number, "kamu adalah angka ganjil")