def main():
    while True:
        print("\n--- MENU ---")
        print("1. Nhập dữ liệu và xem báo cáo")
        print("2. Hướng dẫn sử dụng")
        print("3. Thoát chương trình")
        choice = input("Chọn chức năng (1-3): ")

        if choice == '1':
            num_branches = int(input("Nhập số lượng chi nhánh: "))
            max_total = -1
            max_branch_name = ""

            for b in range(num_branches):
                print(f"\n--- Chi nhánh {b + 1} ---")
                num_classes = int(input("Số lớp học: "))
                total_branch = 0
                low_classes = []

                for c in range(num_classes):
                    while True:
                        students = int(input(f"  Nhập học viên lớp {c + 1}: "))
                        if students < 0:
                            print("  Lỗi: Số học viên không âm!")
                        else:
                            break
                    
                    total_branch += students
                    if students < 10:
                        low_classes.append(c + 1)

                # Thống kê chi nhánh
                print(f"Tổng học viên chi nhánh {b + 1}: {total_branch}")
                if total_branch > max_total:
                    max_total = total_branch
                    max_branch_name = f"Chi nhánh {b + 1}"
                
                # Bẫy 3
                if not low_classes:
                    print("  Thông báo: Không có lớp nào dưới 10 học viên.")
                else:
                    print(f"  Các lớp dưới 10 học viên: {low_classes}")
            
            print(f"\n>>> Chi nhánh đông nhất: {max_branch_name} với {max_total} học viên")

        elif choice == '2':
            print("\nHướng dẫn: Nhập số chi nhánh, sau đó nhập dữ liệu theo từng lớp. Hệ thống sẽ tự động thống kê!")
        elif choice == '3':
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại (Bẫy 2)!")

if __name__ == "__main__":
    main()