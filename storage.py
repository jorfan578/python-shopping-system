import json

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

def save_cart(cart):
    with open("shopping_data.json", "w", encoding="utf-8") as f:
        json.dump(cart, f, ensure_ascii=False, indent=4)
    print("购物车已保存") 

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