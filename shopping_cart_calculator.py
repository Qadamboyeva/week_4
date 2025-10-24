print("SHOPPING CART CALCULATOR")
print("======================================")
def calculate_item_total(quantity, unit_price):
    print(quantity, unit_price)
    return(quantity*unit_price)
def apply_bulk_discount(total, quantity):
 if  quantity >= 10:
    return total*10/100
 elif quantity>=5:
    return total*5/100
 else:
    return 0
 
 
def calculate_tax(subtotal,tax_rate):
   return subtotal*tax_rate/100
def is_eligible_for_free_shipping(subtotal):
   return subtotal >= 50
def process_order(item_name, quantity, unit_price, tax_rate):
    print(item_name, quantity, unit_price, tax_rate)
    item_total=calculate_item_total(quantity,unit_price)
    bulk_discount=apply_bulk_discount (item_total,quantity)   
    subtotal=item_total-bulk_discount
    tax_amount=calculate_item_total(subtotal,tax_rate)
    free_shipping_eligible=is_eligible_for_free_shipping(subtotal)
    final_total=subtotal+tax_amount
    
    print(f' Order receipt for:{item_name}')
    print(f' quantity:{quantity} @${unit_price}:.2f')
    print(f' item total:${item_total:.2f}')
    print(f' Bulk discount :-${bulk_discount}')
    print(f'Subtotal:${subtotal:.2f} ')
    print(f' tax{tax_rate}%):${tax_amount:.2f}')
    print(f'final total:${final_total:.2f}')
    if free_shipping_eligible:
       print("Your order will be shipped for free")
    else:
       shipping_cost=50-subtotal
    print(f' need ${shipping_cost:.2f}more for free shipping')  
    process_order("notebook",12,3.50)    


