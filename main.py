import sys
import logging
from roster_core import display_roster, sign_player, update_player_status, generate_payroll_report

logger = logging.getLogger("rikkei_roster")

def main():
    roster = [
        {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        },
        {
            "player_id": "P02",
            "name": "Oner",
            "role": "Jungle",
            "salary": 3500.0,
            "status": "Active"
        },
        {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("Hệ thống đang đóng. Tạm biệt!")
            logger.info("System shutting down. Program terminated.")
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
            logger.warning("Invalid menu choice selected.")

if __name__ == "__main__":
    main()