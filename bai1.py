delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
transferred_order = []

delivery_orders.append('GE004')
delivery_orders.insert(0, 'GE000')
delivery_orders[2] = 'GE002 - UPDATE'
delivery_orders.remove('GE003-CANCEL')

transferred_order = delivery_orders.pop()

print(f'Danh sách đơn hàng còn lại: {delivery_orders}')
print(f'Đơn hàng được bàn giao: {transferred_order}')