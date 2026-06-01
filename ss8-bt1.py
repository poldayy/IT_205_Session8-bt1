while True:
    print("""
+==========================================+
|      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK    |
+==========================================+
|  1. Nhập và phân tích thông tin video    |
|  2. Chuẩn hóa tên tài khoản              |
|  3. Kiểm tra tính hợp lệ của hashtag     |
|  4. Tìm kiếm và thay thế từ khóa mô tả   |
|  5. Thoát chương trình                   |
+==========================================+
""")

    choice = int(input("> Mời bạn chọn chức năng (1-5): "))

    match choice:
        case 1:
            username = input("Nhập vào tên tài khoản: ")
            video_title = input("Nhập vào tiêu đề video: ")
            video_description = input("Nhập vào mô tả video: ")
            hashtags = input("Nhập vào danh sách hashtag. Lưu ý, mỗi hashtag cách nhau bởi dấu \",\": ")

            # Chuẩn hoá tên tài khoản (bỏ khoảng trắng đầu cuối)
            print(f"Tên tài khoản: {username.strip()}")

            # Chuẩn hoá tiêu đề (bỏ khoảng trắng đầu cuối, viết hoa chữ cái đầu mỗi từ)
            print(f"Tiêu đề video: {video_title.strip().title()}")

            # Chuẩn hoá mô tả (bỏ khoảng trắng đầu cuối)
            print(f"Mô tả video: {video_description.strip()}")

            # Hiển thị độ dài mô tả video
            print(f"Hiển thị độ dài mô tả video: {len(video_description)}")

            # Hiển thị số lượng từ trong mô tả (không dùng mảng)
            # 1. Dùng split
            print(f"Độ dài mô tả video: {len(video_description.split(" "))}")

            # Chuẩn hoá, loại bỏ dấu câu
            # string = "Tôi tên là A, Tôi rất vui khi gặp mọi người. (muốn làm quen mọi người)"
            specific_character = "!?{}()-_=+.,;:"

            for character in specific_character:
                new_video_description = video_description.replace(character, " ")

            # "  " replace " "
            while "  " in new_video_description:
                new_video_description = new_video_description.replace("  ", " ")

            print(f"Hiển thị số lượng từ trong mô tả: {len(new_video_description.split())}")

            # Chuẩn hoá danh sách hashtash (Loại bỏ khoảng trắng)
            new_hashtags = hashtags.replace(",", " ")

            while "  " in new_hashtags:
                new_hashtags = new_hashtags.replace("  ", " ")

            print(f"Số lượng hashtag là: {len(new_hashtags.split())}")

            # Mô tả video chuyển thành chữ thường
            print(f"Mô tả video chuyển thành chữ thường: {video_description.lower()}")

            # Mô tả video chuyển thành chữ hoa
            print(f"Mô tả video chuyển thành chữ hoa: {video_description.upper()}")
        case 2:
            username = input("Nhập vào tên tài khoản: ")
            print(f"Tên tài khoản ban đầu: {username}")
            print(f"Tên tài khoản sau khi chuẩn hóa: @{username.strip().lower()}")
        case 3:
            hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

            if hashtag == "":
                print("Hashtag không được rỗng")

            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")

            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")

            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            else:
                is_valid = True

                for char in hashtag[1:]:
                    if not (char.isalnum() or char == "_"):
                        is_valid = False
                        break

                if is_valid:
                    print("Hashtag hợp lệ")

                    # thêm vào danh sách hashtag hiện tại
                    hashtags += "," + hashtag

                    print("Đã thêm hashtag vào danh sách hiện tại")

                else:
                    print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới")

        case 4:
            if video_description.strip() == "":
                print("Chưa có mô tả video để tìm kiếm")
            else:
                find_keyword = input("Nhập từ khóa cần tìm: ")
                replace_keyword = input("Nhập từ khóa thay thế: ")

                count_keyword = video_description.count(find_keyword)

                if count_keyword > 0:
                    video_description = video_description.replace(
                        find_keyword,
                        replace_keyword
                    )

                    print(f"Số lần xuất hiện: {count_keyword}")
                    print("Mô tả sau khi thay thế:")
                    print(video_description)

                else:
                    print("Không tìm thấy từ khóa trong mô tả video")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")