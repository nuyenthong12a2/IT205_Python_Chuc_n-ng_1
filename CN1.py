import logging


logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


file_handler = logging.FileHandler("system.log", mode="w", encoding="utf-8")
file_handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logger.addHandler(file_handler)


devices_list = [
    {"id": "M01", "location": "Mechanical Shop A", "old_index": 100.5, "new_index": 150.0, "status": "Normal"},
    {"id": "M02", "location": "Warehouse A", "old_index": 200, "new_index": 210.5, "status": "Overload"},
    {"id": "M03", "location": "Assembly Line C", "old_index": 50.0, "new_index": 50.0, "status": "Normal"},
]

def show_devices(devices_list):
    logger.debug(f"Đang hiển thị danh sách gồm {len(devices_list)} thiết bị") # Log vào file

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

  
    header = f"{'Mã Thiết Bị':<14} | {'Vị Trí Phân Xưởng':<20} | {'Chỉ số cũ':<12} | {'Chỉ số mới':<12} | {'Trạng thái':<10}"
    separator = "-" * len(header)
    
    print(f"\n{separator}")
    print(header)
    print(separator)


    for dev in devices_list:
        print(f"{dev['id']:<14} | {dev['location']:<20} | {dev['old_index']:<12.1f} | {dev['new_index']:<12.1f} | {dev['status']:<10}")
    
    print(separator)
    
   
    logger.info("Đã hiển thị danh sách thiết bị thành công") 
    print("\n[Đã ghi lại lịch sử hoạt động vào file system.log]\n")

def main():
    print("----- Menu -----")
    print("1. Hiển thị danh sách")
    print("0. Thoát")
    choice = input("Nhập lựa chọn: ").strip()
    if choice == "1":
        show_devices(devices_list)
    elif choice == "0":
        print("Kết thúc chương trình.")
    else:
        logger.warning("Người dùng nhập sai lựa chọn.")

if __name__ == "__main__":
    main()