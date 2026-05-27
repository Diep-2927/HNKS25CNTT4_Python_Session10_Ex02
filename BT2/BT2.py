playlist = []

while True:
    print("\n" + "=" * 10 + " MENU QUẢN LÝ DANH SÁCH PHÁT " + "=" * 10)
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=" * 49)

    choice = input("Nhập Lựa chọn của bạn: ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        continue  

    if choice == '5':
        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break 

    elif choice == '1':
        print("\n--- THÊM BÀI HÁT ---")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí cụ thể")
        
        choi = input("Nhập Lựa chọn: ").strip()
        if not choi.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
            
        if choi != '1' and choi != '2':
            print("Lựa chọn không hợp lệ, quay lại menu chính.")
            continue

        name_music = input("Nhập tên bài hát: ").strip()
        if name_music == "":
            print("Tên bài hát không được để trống!")
            continue

        if choi == '1':
            playlist.append(name_music)
            print(f"Đã thêm thành công! Số lượng bài hát hiện tại: {len(playlist)}")
        
        elif choi == '2':
            print(f"Nhập số thứ tự muốn chèn (1 đến {len(playlist) + 1}): ")
            index = input().strip()
            
            if not index.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
                
            index_number = int(index)
            
            if index_number < 1 or index_number > len(playlist) + 1:
                print("Vị trí không hợp lệ.")
            else:
                index_insert = index_number - 1
                playlist.insert(index_insert, name_music)
                print(f"Đã thêm thành công! Số lượng bài hát hiện tại: {len(playlist)}")

    elif choice == '2' or choice == '3' or choice == '4':
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue

        if choice == '2':
            print("\n--- DANH SÁCH PHÁT ---")
            stt = 1
            for music in playlist:
                print(f"{stt}. {music}")
                stt += 1
            print(f"\nTổng số bài hát: {len(playlist)}")

        elif choice == '3':
            print("\n--- XÓA BÀI HÁT ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            
            choi = input("Nhập Lựa chọn: ").strip()
            if not choi.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue

            if choi == '1':
                music_del = input("Nhập tên bài hát cần xóa: ").strip()
                if music_del in playlist:
                    playlist.remove(music_del)
                    print(f"Đã xóa bài hát [{music_del}] khỏi danh sách.")
                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")
            
            elif choi == '2':
                print(f"Nhập số thứ tự cần xóa (1 đến {len(playlist)}): ")
                music_del = input().strip()
                
                if not music_del.isdigit():
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                    continue
                    
                index_del = int(music_del)
                
                if index_del < 1 or index_del > len(playlist):
                    print("Vị trí không hợp lệ.")
                else:
                    index_xoa = index_del - 1
                    deleted = playlist.pop(index_xoa)
                    print(f"Đã xóa bài hát [{deleted}] khỏi danh sách.")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == '4':
            print("\n--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")
            
            arrange = input("Nhập Lựa chọn: ").strip()
            if not arrange.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue

            if arrange == '1':
                playlist.sort()
                print("Đã sắp xếp danh sách phát theo bảng chữ cái A-Z thành công!")
            
            elif arrange == '2':
                print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")
                three_start = playlist[:3]
                stt = 1
                for music in three_start:
                    print(f"{stt}. {music}")
                    stt += 1
            else:
                print("Lựa chọn không hợp lệ.")
                
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5.")