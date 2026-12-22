import json
import datetime


def save_cart():
    with open("shopping_data.json", "w", encoding="utf-8") as f:
        json.dump(cart, f, ensure_ascii=False, indent=4)
    print("购物车已保存")
    # open打开shopping_data.json文件,不存在会自动创建，存在会覆盖
    # with open打开文件，自动保存并关闭
    # json.dump将cart数据写入文件f中，ensure_ascii=False表示不将中文转为ascii码，indent=4表示缩进4个空格


def load_cart():
    try:
        with open("shopping_data.json", "r", encoding="utf-8") as f:
            data = json.load(f)

            return {
                int(key): value
                for key, value in data.items()
            }
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("购物车文件为空或格式错误,已创建空购物车!")
        return {}
        # "r"表示以只读方式打开文件,json.load从文件f中加载数据

#读取历史订单
def load_orders():
    try:
        with open("orders.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("订单文件为空或格式错误,已创建空订单列表!")
        return []


#保存订单
def save_orders(orders):
    with open("orders.json", "w", encoding="utf-8") as f:
        json.dump(orders, f, ensure_ascii=False, indent=4)


#改造结账函数
def checkout():
    global cart

    if not cart:
        print("购物车为空,无法结账!")
        return
    orders = load_orders()
    order_items=[]
    total=0

    for product_id, quantity in cart.items():
        product = products[product_id]
        name=product["name"]
        price=product["price"]
        order_items.append({
            "name": name,
            "price": price,
            "quantity": quantity
        })
        total+=price*quantity

    order={
        "order_id": len(orders) + 1,
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": order_items,
        "total": total
    }
    orders.append(order)
    save_orders(orders)
    cart.clear()
    save_cart()
    print("结账完成，感谢光临!")
    print("订单编号:", order["order_id"])
    print("订单总价:", order["total"])


#历史订单查看
def show_orders():
    orders=load_orders()
    if not orders:
        print("暂无订单")

    for order in orders:
        print("\n订单编号:", order['order_id'])
        print("订单时间:", order['time'])
        print("订单总价:", order['total'])

        for item in order['items']:
            print(item['name'],"单价",item["price"] ,"数量",item['quantity'])

#商品信息
products={
    1:{"name":"苹果","price":10},
    2:{"name":"香蕉","price":5},
    3:{"name":"橘子","price":8},
    4:{"name":"葡萄","price":15},
    5:{"name":"西瓜","price":20},
    6:{"name":"菠萝","price":12},
    7:{"name":"芒果","price":18},
    8:{"name":"荔枝","price":25},
    9:{"name":"龙眼","price":17},
    10:{"name":"猕猴桃","price":22}
}
#购物车
cart={}

#1.展示商品
def show_products():
    print("\n====商品列表====")

    for key,value in products.items():
        print(
            f"{key}.{value['name']}"
            f"  价格:{value['price']}元"
        )

#2.添加商品
def add_to_cart():
    show_products()
    try:
        product_id=int(input("请输入商品编号:"))
        if product_id not in products:
            print("商品编号不存在")
            return
        quantity=int(input("请输入购买数量:"))
        if quantity<=0:
            print("购买数量必须大于0")
            return
        if product_id in cart:
            cart[product_id]+=quantity
        else:
            cart[product_id]=quantity
        print(f"已添加{quantity}个{products[product_id]['name']}到购物车")
        save_cart()
    except ValueError:
        print("输入有误，请重新输入")

def delete_from_cart():
    show_products()
    try:
        product_id=int(input("请输入商品编号:"))
        if product_id in products:
            print("商品编号存在")

        quantity=int(input("请输入减少数量:"))
        if quantity<=0:
            print("减少数量必须大于0")

        if product_id in cart:
            if cart[product_id]>quantity:
                cart[product_id]-=quantity
            else:
                del cart[product_id]
            print(f"已从购物车删除{quantity}个{products[product_id]['name']}")
            save_cart()
    except ValueError:
        print("输入有误，请重新输入")
    except KeyError:
        print("商品编号不存在")

#3.查看购物车
def show_cart():
    print("\n====购物车====")

    if not cart:
        print("购物车为空")
        return
    for product_id,quantity in cart.items():
        print(
            f"{products[product_id]['name']}"
            f"  数量:{quantity}"
            f"  小计:{products[product_id]['price']*quantity}元"
        )

#4.计算总价
def calculate_total():
    total=0
    for product_id,quantity in cart.items():
        total+=products[product_id]['price']*quantity
        print(f"  小计:{products[product_id]['price'] * quantity}元")
    return total




#5.结账
import datetime

def checkout():
    if not cart:
        print("购物车为空")
        return

    show_cart()

    total = calculate_total()
    print(f"\n购物车总价为:{total}元")

    # 读取历史订单
    orders = load_orders()

    # 创建本次订单
    order = {
        "order_id": len(orders) + 1,
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": [],
        "total": total
    }

    # 保存本次购买的商品
    for product_id, quantity in cart.items():
        product = products[product_id]

        order["items"].append({
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity
        })

    # 将订单加入历史订单
    orders.append(order)

    # 保存订单
    save_orders(orders)

    print("订单保存成功！")
    print("当前订单数量：", len(orders))

    # 清空购物车
    cart.clear()
    save_cart()

    print("结账完成，感谢光临！")

#6.主程序
def main():
    global cart
    cart = load_cart()
    while True:
        print("\n====欢迎光临====")
        print("1.展示商品")
        print("2.添加商品")
        print("3.查看购物车")
        print("4.计算总价")
        print("5.结账")
        print("6.退出")
        print("7.删除商品")
        print("8.查看订单")
        choice=input("请输入你的选择:")
        if choice=="1":
            show_products()
        elif choice=="2":
            add_to_cart()
        elif choice=="3":
            show_cart()
        elif choice=="4":
            calculate_total()
        elif choice=="5":
            checkout()
        elif choice=="6":
            print("感谢光临，再见")
            break
        elif choice=="7":
            delete_from_cart()
        elif choice=="8":
            show_orders()
        else:
            print("输入有误，请重新输入")

#运行程序
if __name__=="__main__":
    main()
