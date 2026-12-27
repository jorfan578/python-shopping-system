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
cart={}

#1.展示商品
def show_products():
    print("\n====商品列表====")

    for key,value in products.items():
        print(
            f"{key}.{value['name']}"
            f"  价格:{value['price']}元"
        )    