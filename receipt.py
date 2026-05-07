#Print header 
print ("=" * 50)
title = "STORE RECEIPT"
print (title.center(50))
print ("=" * 50)

#Product Details as Strings
item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"


item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"


item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"  #7.5% sales tax

#Converting string into appropiate types 

# float data type will convert the string value  into a number with decimal point
# integer data type will convert the string into a a whole number
notebook_price = float(item1_price)  
notebook_qty = int(item1_qty)

pen_pack_price = float(item2_price)
pen_pack_qty = int(item2_qty)

backpack_price = float(item3_price)
backpack_qty = int (item3_qty)

tax_rate_percentage = float(tax_rate)  

#Calculate each total ( price * qty)

notebook_total = float(notebook_price * notebook_qty)
pen_pack_total = float(pen_pack_price * pen_pack_qty)
backpack_total = float (backpack_price * backpack_qty)

#Calculate the subtotal price 
subtotal = notebook_total + pen_pack_total + backpack_total

#Calculate the tax amount 
tax_amount = float(subtotal * tax_rate_percentage)

#Calculate the Total
grand_total = (subtotal + tax_amount)

#OUTPUT
print(f"{item1_name} {' ' *10}${notebook_price} X {notebook_qty} {' ' *10}${notebook_total:.2f}")
print(f"{item2_name} {' ' *10}${pen_pack_price} X {pen_pack_qty} {' ' *10} ${pen_pack_total:.2f}")
print(f"{item3_name} {' ' *10}${backpack_price} X {backpack_qty}{' ' *10}${backpack_total:.2f}")


print ("-" * 50)
print(f"Subtotal: {' ' *29}${subtotal}")
print(f"Tax ({tax_rate_percentage * 100}%):{' ' *29}${tax_amount:.2f}")

print ("=" * 50)

print(f"TOTAL:{' ' * 33}${grand_total:.2f}")

print ("=" * 50)