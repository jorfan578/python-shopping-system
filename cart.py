
from products import products
from storage import save_cart


def add_to_cart(cart):
    product_id = int(input("请输入商品编号："))

    if product_id not in products:
        print("商品不存在！")
        return

    quantity = int(input("请输入购买数量："))

    if quantity <= 0:
        print("数量必须大于0！")
        return

    cart[product_id] = cart.get(product_id, 0) + quantity

    save_cart(cart)

    print("添加成功！")


def show_cart(cart):
    if not cart:
        print("购物车为空！")
        return

    print("\n===== 购物车 =====")

    for product_id, quantity in cart.items():
        product = products[product_id]

        subtotal = product["price"] * quantity

        print(
            f"{product['name']} "
            f"数量：{quantity} "
            f"小计：{subtotal}元"
        )


def calculate_total(cart):
    total = 0

    for product_id, quantity in cart.items():
        total += products[product_id]["price"] * quantity

    return total


def remove_from_cart(cart):
    product_id = int(input("请输入要删除的商品编号："))

    if product_id not in cart:
        print("购物车中没有这个商品！")
        return

    del cart[product_id]

    save_cart(cart)

    print("删除成功！")
