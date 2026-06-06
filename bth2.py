import functools
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",          
    "P05-Cáp Sạc Nhanh-150000VND-4.2"    
]

def get_valid_product():
    valid_data = []

    for item in product_list:
        parts = item.split("-")

        if len(parts) == 4 and parts[2].isdigit():
            valid_data.append({
                "id": parts[0],
                "name": parts[1],
                "price": int(parts[2]),    
                "rating": float(parts[3])
            })
        else:
            print(f"Bỏ qua sản phẩm lỗi {item}")    
    
    return valid_data

def display_labels():
    print("\n=== DANH SÁCH SẢN PHẨM ===")

    for p in get_valid_product():
        print(f"Mã: {p['id']:<10} | Tên: {p['name']:<20} | Giá: {p['price']:,} VND | Rating: {p['rating']}*")        


def sort_products():
    print("Sắp xếp sản phẩm")
    global product_list

    products = get_valid_product()

    products.sort(key=lambda p: (-p['rating'], p['price']))

    product_list  = [
        f"{p['id']}-{p['name']}-{p['price']}-{p['rating']}"
        for p in products
    ]
    print("Đã sắp xếp thành công! Danh sách mới:")
    for idx, item in enumerate(product_list, start=1): print(f"{idx}. {item}")

def calculate_total_warehouse_value():
    print("\n === TỔNG GIÁ TRỊ KHO ===")

    products = get_valid_product()

    if not products:
        print("Danh sách sản phẩm hợp lệ hiện đang trống")
        return
    
    total_value = functools.reduce(lambda acc, cur: acc + cur, [p['price'] for p in products])
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")

def main():
    while True:
        choice = input("""\n============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
Chọn chức năng (1-4): """)

        match choice:
            case '1':
                display_labels()
            
            case '2':
                sort_products()
            
            case '3':
                calculate_total_warehouse_value()

            case '4':
                print("Đang thoát hệ thống")
                break
            case _:
                print("Lựa chọn sai yêu cầu chọn lại")

main()