print("hello")
print("welcome to Riyansh`s cake bakery")
print("if u dont want cake go next doors")

menu["mammas cake","choco cake","lemon cake","vanilla cake","fruit cake"]
pric[20.00,18.99,19.87,20.00,23.00]
#swiss francs


print('ITEM', 'PRICE (swiss francs), excl. Tax', sep='\t\t\t')
for jj in range(len(menu)):
    print(str(jj+1)+'. '+menu[jj], price[jj], sep='\t\t')


shoppingcart=[]
shoppingquant=[]
shoppingcomplete=0

while shopping == 0:
    order = int(input('Enter 1 to 5 to select a cake, 6 to proceed to checkout.\n')) 
   

print('You selected', menu[order-1])
quant = int(input('How many cakes do you wish to purchase?\n'))





if menu[order-1] in shoppingcart:
            idx = shoppingcart.index(menu[order-1])
            shoppingquant[idx]+=quant
            shoppingcart.append(menu[order-1])        
            shoppingquant.append(quant)        
            print('Added to shopping cart:', quant, 'units of', menu[order-1])
elif order == 6:
    shoppingcomplete = 1
else: 
    print("Sorry that was not a valid input.")

print()
print() 
print(" ur shopping cat :")

print(shopping_cart[kk], shopping_quant[kk], unit_price, tot_price, sep='\t\t\t')

grandtot = 0.0
print('ITEM', 'QUANT', 'CAKE PRICE', 'TOTAL', sep='\t\t\t')    
for jj in range(len(shoppingcart)):
    idx = menu.index(shoppingcart[jj])
    unitprice=price[idx]
    totprice = round(unitprice*shoppingquant[jj], 2)
    grandtot += totprice
    print(shoppingcart[kk], shoppingquant[kk], unitprice, totprice, sep='\t\t\t')

    

grandtot = round(grandtot, 2)

print()
print()
print()

print("your total price in (swiss francs) is ",grandtot)


print()
print()


range_500 = 500* (grandtot//500*+1)
distance_500 + range_500 - grandtot

print ("if u want to buy a cakes(swiss francs)",range_500,"you will get discount on the cakes")

discountdesired = input("Would you like this ultra discount? (YES/NO)")

if answer == YES :
  print("What request would you like?")
for jj in range(len(menu)):
    add quant.append((int(range_500//price[jj]+1)))
    print(str(jj+1), '. Add', menu[jj], str(add quant[jj]), 'cakes')
    addon = intinput('Please indicate your preference')

if menu[addon-1] in shoppingcart:
idx = shoppingcart.index(menu[add_on-1])
shoppingquant[idx]+=addquant[add_on-1] has beenn
else:
shoppingcart.append(menu[addon-1])        
shoppingquant.append(add quant[addon-1])        

    print('shopping cart has been updated')
    print('Proceed to checkout')    
else:
    print('Proceed to checkout')

grandtot = 0

print("ITEM","QUANT","CAKE PRICE","TOTAL")
for jj in range (len(shoppingcart)):
idx = menu.index(shoppingcart[jj])
cakeprice = price[jj]
totprice = round(cakeprice*shoppingquant)
grandtot += totprice
print(shoppingcart[jj], shoppingquant[jj], cakeprice, totprice, sep='\t\t\t')


discountrate = 10,0
taxrate = 10,0

if discountdesired = "YES"
   discount = round(discountrate/100.0*grandtot ,2)
else:
    discount = 0
    tax = round(taxrate/100.0*(grandtot-discount), 2)






print("you have to pay"(grandtot)"for my incredible cakes")
print ("your discuont is" (discount)
print("Tax is"(tax)
print("in total you have to pay(swiss francs)"(grandtot-discount+tax)

print ("enjoy my cakes")
print ("seeyou later alligator")



