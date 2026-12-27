
from products import show_products
from cart import add_to_cart, show_cart, remove_from_cart
from orders import checkout, show_orders
from storage import load_cart


def main():
    cart = load_cart()

    while True:
        print("\n===== 购物系统 =====")
        print("1. 查看商品")
        print("2. 添加商品")
        print("3. 查看购物车")
        print("4. 删除商品")
        print("5. 结账")
        print("6. 查看历史订单")
        print("0. 退出系统")

        choice = input("请选择：")

        if choice == "1":
            show_products()

        elif choice == "2":
            add_to_cart(cart)

        elif choice == "3":
            show_cart(cart)

        elif choice == "4":
            remove_from_cart(cart)

        elif choice == "5":
            checkout(cart)

        elif choice == "6":
            show_orders()

        elif choice == "0":
            print("欢迎下次光临！")
            break

        else:
            print("输入错误，请重新选择！")


if __name__ == "__main__":
    main()
