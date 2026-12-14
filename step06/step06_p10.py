# Name: Luke Sprecher
# Date: 14 Dec 2026
# Program: Build a packing list

packing_list = []
item = input("Item (done to stop): ")

while item != "done":
    packing_list.append(item)
    item = input("Item (done to stop): ")

print(f"You packed {len(packing_list)} items:")
for packed_item in packing_list:
    print(f"- {packed_item}")
