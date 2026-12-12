# Clothing Store Billing System

customer_name = input("Enter Customer Name: ")
garment_name = input("Enter Garment Name: ")
price = float(input("Enter Price of one garment: "))
quantity = int(input("Enter Number of Garments: "))

# Calculate total amount
total_amount = price * quantity

# Display Bill
print("\n================================")
print("             BILL")
print("================================")
print("Customer Name :", customer_name)
print("Garment Name  :", garment_name)
print("Price per Unit: Rs.", price)
print("Quantity      :", quantity)
print("Total Amount  : Rs.", total_amount)
print("================================")