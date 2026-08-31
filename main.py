# バグ1: 可変デフォルト引数 (mutable default)
def add_item_to_cart(item, cart=[]):
    cart.append(item)
    return cart

def process_user_data(user):
    # バグ2: user が None の場合の TypeError / "email" キーがない場合の KeyError
    name = user["name"].upper()
    email = user["email"]
    return f"{name} <{email}>"

def calculate_average(numbers):
    # バグ3: 0割 (ZeroDivisionError) ハンドリング欠落
    return sum(numbers) / len(numbers)
