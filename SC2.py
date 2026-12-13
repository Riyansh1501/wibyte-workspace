print("hello")
print("welcome to Riyansh's cake bakery")
print("if you don't want cake, go next door")

menu = ["mammas cake", "choco cake", "lemon cake", "vanilla cake", "fruit cake"]
price = [20.00, 18.99, 19.87, 20.00, 23.00]
# swiss francs

print('ITEM', 'PRICE (swiss francs), excl. Tax', sep='\t\t\t')
for jj in range(len(menu)):
    print(str(jj + 1) + '. ' + menu[jj], price[jj], sep='\t\t')

shoppingcart = []
shoppingquant = []
shoppingcomplete = 0

while shoppingcomplete == 0:
    order = int(input('Enter 1 to 5 to select a cake, 6 to proceed to checkout.\n'))

    if order == 6:
        shoppingcomplete = 1
    elif order >= 1 and order <= 5:
        print('You selected', menu[order - 1])
        quant = int(input('How many cakes do you wish to purchase?\n'))

        if quant > 0:
            if menu[order - 1] in shoppingcart:
                idx = shoppingcart.index(menu[order - 1])
                shoppingquant[idx] += quant
            else:
                shoppingcart.append(menu[order - 1])
                shoppingquant.append(quant)

            print('Added to shopping cart:', quant, 'units of', menu[order - 1])
        else:
            print('Please enter a quantity greater than zero.')
    else:
        print("Sorry, that was not a valid input.")

print()
print()
print("your shopping cart:")

grandtot = 0.0
print('ITEM', 'QUANT', 'CAKE PRICE', 'TOTAL', sep='\t\t\t')
for jj in range(len(shoppingcart)):
    idx = menu.index(shoppingcart[jj])
    unitprice = price[idx]
    totprice = round(unitprice * shoppingquant[jj], 2)
    grandtot += totprice
    print(shoppingcart[jj], shoppingquant[jj], unitprice, totprice, sep='\t\t\t')

grandtot = round(grandtot, 2)

print()
print()
print()

print("your total price in (swiss francs) is", grandtot)

print()
print()

range_500 = 500 * (grandtot // 500 + 1)
distance_500 = range_500 - grandtot

print("if you want to buy cakes worth", range_500,
      "swiss francs, you will get a discount on the cakes")

discountdesired = input("Would you like this ultra discount? (YES/NO) ").upper()

if discountdesired == "YES":
    print("What cake would you like?")
    addquant = []

    for jj in range(len(menu)):
        addquant.append(int(distance_500 // price[jj]) + 1)
        print(str(jj + 1) + '. Add', menu[jj], str(addquant[jj]), 'cakes')

    addon = int(input('Please indicate your preference: '))

    if addon >= 1 and addon <= 5:
        if menu[addon - 1] in shoppingcart:
            idx = shoppingcart.index(menu[addon - 1])
            shoppingquant[idx] += addquant[addon - 1]
        else:
            shoppingcart.append(menu[addon - 1])
            shoppingquant.append(addquant[addon - 1])

        print('shopping cart has been updated')
        print('Proceed to checkout')
    else:
        print("Sorry, that was not a valid input.")
        discountdesired = "NO"
        print('Proceed to checkout')
else:
    print('Proceed to checkout')

grandtot = 0.0

print("ITEM", "QUANT", "CAKE PRICE", "TOTAL")
for jj in range(len(shoppingcart)):
    idx = menu.index(shoppingcart[jj])
    cakeprice = price[idx]
    totprice = round(cakeprice * shoppingquant[jj], 2)
    grandtot += totprice
    print(shoppingcart[jj], shoppingquant[jj], cakeprice, totprice, sep='\t\t\t')

grandtot = round(grandtot, 2)

discountrate = 10.0
taxrate = 10.0

if discountdesired == "YES" and grandtot >= range_500:
    discount = round(discountrate / 100.0 * grandtot, 2)
else:
    discount = 0.0

tax = round(taxrate / 100.0 * (grandtot - discount), 2)

print("you have to pay", grandtot, "for my incredible cakes")
print("your discount is", discount)
print("Tax is", tax)
print("in total you have to pay (swiss francs)", round(grandtot - discount + tax, 2))

print("enjoy my cakes")
print("see you later, alligator")
