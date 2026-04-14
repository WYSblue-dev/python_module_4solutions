item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"
# I convert the original str to an int with the quantity as well and perform
# my multiplication problem and assign that value to a variable.
# The use of float on the price is due to the number being a floating point
# decimal, and the use of int on the second is due to only whole numbers apply.
item1_total = float(item1_price) * int(item1_qty)

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"
# I convert the original str to an int with the quantity as well and perform
# my multiplication problem and assign that value to a variable.
# The use of float on the price is due to the number being a floating point
# decimal, and the use of int on the second is due to only whole numbers apply.
item2_total = float(item2_price) * int(item2_qty)

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"
# I convert the original str to an int with the quantity as well and perform
# my multiplication problem and assign that value to a variable.
# The use of float on the price is due to the number being a floating point
# decimal, and the use of int on the second is due to only whole numbers apply.
item_3_total = float(item3_price) * int(item3_qty)

tax_rate = "0.075"  # 7.5% sales tax

subtotal = item1_total + item2_total + item_3_total

clean_equal = "=" * 40
clean_dash = "-" * 40

# codex showed the use of this in the previous module where we can use the docstring esc format
# for a multiline printout which seems nice to read to a degree. Also is a literal print in the
# aspect of not needing the \n to move variable values to a new line.

# should be noted we could've used the totals vars we created but just for fun didn't in the first
# calculations listings

# I converted the tax rate in the equation down below for the purpose of
# practice as well with the type converion there.

# I also hard validated the 'total' str with type checking and used the upper
# function to make it all caps. Also str concatination.
clean_store_receipt = f"""
{clean_equal}
\tSTORE RECEIPT
{clean_equal}
{item1_name}\t${item1_price} x {item1_qty}\t ${float(item1_price)*int(item1_qty)}
{item2_name}\t${item2_price} x {item2_qty}\t ${item2_total:.2f}
{item3_name}\t${item3_price} x {item3_qty}\t ${float(item3_price)*int(item3_qty)}
{clean_dash}
Subtotal:\t\t\t ${item1_total+item2_total+item_3_total}
Tax ({float(tax_rate)*100}%):\t\t\t ${round(subtotal * float(tax_rate), ndigits=2)}
{clean_equal}
{str('total').upper()+':'}\t\t\t\t ${round(subtotal*float(tax_rate), ndigits=2)+subtotal}
{clean_equal}
"""
print(clean_store_receipt)
# ========================================
#   STORE RECEIPT
# ========================================
# Notebook        $4.99 x 2     $9.98
# Pen Pack        $7.50 x 1     $7.50
# Backpack        $34.99 x 1    $34.99
# ----------------------------------------
# Subtotal:                     $52.47
# Tax (7.5%):                   $3.94
# ========================================
# TOTAL:                        $56.41
# ========================================
