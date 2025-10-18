def create_simple_price_list():
    price_list = {}
    while True:
        item_name = input("Назва товару (або 'СТОП' для завершення): ")

        if item_name.upper() == 'СТОП':
            break

        price_input = input("Вкажіть його ціну: ")
        price = float(price_input) 

        price_list[item_name] = price

    return price_list
products = create_simple_price_list()
choosePrice = []
for product, price  in products.items():
    if price > 50 and price < 150:
        choosePrice.append(product)

print(choosePrice)
