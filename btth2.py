""" Khởi tạo vòng lặp vô hạn (While True):
    Hiển thị giao diện MENU (1 đến 5)
    Bắt bẫy nhập lựa chọn bằng khối Try...Except ValueError:
        Nếu nhập không phải số -> Báo lỗi, yêu cầu nhập lại
        Nếu số không thuộc [1, 2, 3, 4, 5] -> Báo lỗi, yêu cầu nhập lại

    Nếu lựa chọn == 1:
        Nhập shop_name, product_name, description, category, raw_keywords
        Nếu shop_name.strip() rỗng -> Báo lỗi "Tên shop không được bỏ trống"
        Nếu description.strip() rỗng -> Báo lỗi "Mô tả sản phẩm không được rỗng"
        Xử lý chuẩn hóa các chuỗi theo yêu cầu đề bài bằng .strip(), .title(), .lower()
        Tách từ khóa bằng .split(",") và làm sạch
        In báo cáo tổng hợp chi tiết

    Nếu lựa chọn == 2:
        Nếu chưa chạy Chức năng 1 -> Thông báo yêu cầu nhập dữ liệu trước
        Xử lý shop_name: xóa khoảng trắng đầu cuối -> viết thường -> tách từ và nối lại bằng "-"
        Nếu chuỗi chưa bắt đầu bằng "shop-" -> Thêm "shop-" vào đầu
        Hiển thị kết quả

    Nếu lựa chọn == 3:
        Nếu chưa chạy Chức năng 1 -> Thông báo yêu cầu nhập dữ liệu trước
        Nhập voucher_code cần kiểm tra
        Kiểm tra tuần tự các điều kiện rỗng, khoảng trắng, độ dài, isupper, isalnum, startswith
        Nếu tất cả đều thỏa mãn -> Thêm vào danh sách và in kết quả

    Nếu lựa chọn == 4:
        Nếu chưa chạy Chức năng 1 -> Thông báo yêu cầu nhập dữ liệu trước
        Nhập từ khóa tìm kiếm và thay thế
        Nếu từ khóa có trong description -> Đếm số lần, thay thế bằng .replace() và in kết quả
        Ngược lại -> Báo không tìm thấy

    Nếu lựa chọn == 5:
        In thông báo "Thoát chương trình" và dùng câu lệnh break để dừng
          """

# Khởi tạo các biến toàn cục để lưu trữ trạng thái sản phẩm trong bộ nhớ
shop_name = ""
product_name = ""
description = ""
category = ""
keywords_list = []
voucher_list = []  
is_data_loaded = False 

while True:
    print("\n" + "="*60)
    print(" HỆ THỐNG QUẢN LÝ & CHUẨN HÓA THÔNG TIN SẢN PHẨM E-COMMERCE ")
    print("="*60)
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    print("="*60)
    
    try:
        choice = int(input("Mời nhân viên vận hành chọn chức năng (1-5): "))
        if choice < 1 or choice > 5:
            print(" Lỗi: Lựa chọn không hợp lệ! Vui lòng nhập số trong khoảng từ 1 đến 5.")
            continue
    except ValueError:
        print(" Lỗi: Lựa chọn không hợp lệ! Vui lòng nhập một số nguyên.")
        continue

    if choice == 1:
        print("\n--- [CHỨC NĂNG 1: NHẬP DỮ LIỆU & THỐNG KÊ] ---")
        input_shop = input("Nhập tên shop: ")
        input_product = input("Nhập tên sản phẩm: ")
        input_description = input("Nhập mô tả sản phẩm: ")
        input_category = input("Nhập danh mục sản phẩm: ")
        input_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
        
        # Bẫy 1: Tên shop rỗng hoặc chỉ chứa khoảng trắng
        if not input_shop.strip():
            print(" Lỗi: Tên shop không được bỏ trống")
            continue
            
        # Bẫy 2: Mô tả sản phẩm rỗng hoặc chỉ chứa khoảng trắng
        if not input_description.strip():
            print(" Lỗi: Mô tả sản phẩm không được rỗng")
            continue
            
        # Lưu dữ liệu vào biến hệ thống sau khi vượt qua các bẫy lọc dữ liệu
        shop_name = input_shop
        product_name = input_product
        description = input_description
        category = input_category
        is_data_loaded = True
        
        # Chuẩn hóa danh sách từ khóa (loại bỏ khoảng trắng thừa của từng từ khóa)
        keywords_list = [kw.strip() for kw in input_keywords.split(",") if kw.strip()]
        
        # Tiến hành các bước chuẩn hóa chuỗi phục vụ hiển thị báo cáo
        clean_shop = shop_name.strip()
        clean_product = product_name.strip().title()
        clean_description = description.strip()
        
        # Chuẩn hóa khoảng trắng danh mục và chuyển thành chữ thường
        clean_category = " ".join(category.strip().split()).lower()
        
        # Hiển thị báo cáo đầu ra tổng hợp
        print("\n BÁO CÁO CHUẨN HÓA THÔNG TIN SẢN PHẨM:")
        print(f"+ Tên shop (Đã xóa khoảng trắng đầu cuối): '{clean_shop}'")
        print(f"+ Tên sản phẩm (Chuẩn hóa viết hoa chữ đầu): '{clean_product}'")
        print(f"+ Mô tả sản phẩm (Đã xóa khoảng trắng): '{clean_description}'")
        print(f"+ Độ dài mô tả sản phẩm: {len(clean_description)} ký tự")
        print(f"+ Danh mục sản phẩm (Chuẩn hóa chữ thường): '{clean_category}'")
        print(f"+ Danh sách từ khóa tìm kiếm: {keywords_list}")
        print(f"+ Số lượng từ khóa tìm kiếm: {len(keywords_list)}")
        print(f"+ Mô tả sản phẩm dạng CHỮ THƯỜNG: {clean_description.lower()}")
        print(f"+ Mô tả sản phẩm dạng CHỮ HOA: {clean_description.upper()}")

    elif choice == 2:
        print("\n--- [CHỨC NĂNG 2: CHUẨN HÓA TÊN SHOP] ---")
        if not is_data_loaded:
            print(" Cảnh báo: Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        # 1. Loại bỏ khoảng trắng đầu cuối và chuyển về chữ thường
        shop_processed = shop_name.strip().lower()
        # 2. Thay thế khoảng trắng giữa các từ bằng dấu gạch ngang '-' (Xử lý cả khoảng trắng kép thừa)
        words = shop_processed.split()
        normalized_shop = "-".join(words)
        # 3. Thêm tiền tố shop- ở đầu nếu chưa có
        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop
            
        print(f"-> Tên shop ban đầu: '{shop_name}'")
        print(f"-> Tên shop sau khi được chuẩn hóa: '{normalized_shop}'")

    elif choice == 3:
        print("\n--- [CHỨC NĂNG 3: KIỂM TRA MÃ GIẢM GIÁ] ---")
        if not is_data_loaded:
            print(" Cảnh báo: Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        chk_voucher = input("Nhập mã giảm giá cần kiểm tra: ")
        
        # Quy tắc 1: Mã giảm giá không được rỗng
        if not chk_voucher.strip():
            print(" Không hợp lệ: Mã giảm giá không được rỗng!")
        # Quy tắc 2: Không được chứa khoảng trắng
        elif " " in chk_voucher:
            print(" Không hợp lệ: Mã giảm giá không được chứa khoảng trắng!")
        # Quy tắc 3: Độ dài từ 6 đến 12 ký tự
        elif not (6 <= len(chk_voucher) <= 12):
            print(f" Không hợp lệ: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự! (Hiện tại: {len(chk_voucher)})")
        # Quy tắc 4: Viết hoa toàn bộ
        elif not chk_voucher.isupper():
            print(" Không hợp lệ: Mã giảm giá phải được viết hoa toàn bộ!")
        # Quy tắc 5: Chỉ được chứa chữ cái và chữ số (isalnum)
        elif not chk_voucher.isalnum():
            print(" Không hợp lệ: Mã giảm giá chỉ được chứa chữ cái và chữ số!")
        # Quy tắc 6: Phải bắt đầu bằng chuỗi "SALE"
        elif not chk_voucher.startswith("SALE"):
            print(" Không hợp lệ: Mã giảm giá phải bắt đầu bằng chuỗi SALE!")
        else:
            print(" Mã giảm giá hợp lệ")
            # Thêm mã giảm giá vào hệ thống nếu chưa trùng lặp
            if chk_voucher not in voucher_list:
                voucher_list.append(chk_voucher)
                print(f"-> Đã thêm thành công mã '{chk_voucher}' vào danh sách sản phẩm.")
            else:
                print("ℹ Thông báo: Mã giảm giá này đã tồn tại sẵn trong hệ thống.")
                
            print(f"-> Danh sách mã giảm giá hiện tại của sản phẩm: {voucher_list}")

    elif choice == 4:
        print("\n--- [CHỨC NĂNG 4: TÌM KIẾM & THAY THẾ] ---")
        if not is_data_loaded:
            print(" Cảnh báo: Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        print(f"Mô tả sản phẩm hiện tại:\n{description}")
        search_kw = input("Từ khóa cần tìm: ")
        replace_kw = input("Từ khóa thay thế: ")
        
        # Kiểm tra từ khóa cần tìm có tồn tại trong mô tả hay không
        if search_kw in description:
            match_count = description.count(search_kw)
            # Cập nhật trực tiếp vào biến description của hệ thống
            description = description.replace(search_kw, replace_kw)
            
            print(f"-> Số lần xuất hiện của từ khóa: {match_count}")
            print(f"-> Mô tả sau khi thay thế:\n{description}")
        else:
            print(f" Không tìm thấy từ khóa '{search_kw}' trong mô tả sản phẩm hiện tại.")
    elif choice == 5:
        print("\n Hệ thống kiểm duyệt dữ liệu Shopee đóng. Thoát chương trình thành công!")
        break