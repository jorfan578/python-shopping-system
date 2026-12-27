
import datetime

from products import products
from cart import calculate_total, show_cart
from storage import load_orders, save_orders, save_cart


def checkout(cart):
    if not cart:
        print("购物车为空！")
        return

    show_cart(cart)

    total = calculate_total(cart)

    orders = load_orders()

    order = {
        "order_id": len(orders) + 1,
        "time": datetime.datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "items": [],
        "total": total
    }

    for product_id, quantity in cart.items():
        product = products[product_id]

        order["items"].append({
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity
        })

    orders.append(order)

    save_orders(orders)

    cart.clear()
    save_cart(cart)

    print("结账成功！")
    print("订单编号：", order["order_id"])
    print("订单总价：", total)


def show_orders():
    orders = load_orders()

    if not orders:
        print("暂无历史订单！")
        return

    for order in orders:
        print("\n订单编号：", order["order_id"])
        print("下单时间：", order["time"])
        print("总价：", order["total"])

        for item in order["items"]:
            print(
                item["name"],
                "数量：", item["quantity"],
                "单价：", item["price"]
            )
