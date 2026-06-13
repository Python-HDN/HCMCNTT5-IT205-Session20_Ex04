import logging

logger = logging.getLogger("rikkei_roster")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler("roster_app.log", encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter("[%(asctime)s] - [%(levelname)s] - %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

def calculate_actual_salary(salary: float, status: str) -> float:
    """
    Tính toán mức lương thực nhận của tuyển thủ dựa trên trạng thái thi đấu.

    Args:
        salary (float): Mức lương gốc hàng tháng.
        status (str): Trạng thái thi đấu ('Active' hoặc 'Benched').

    Returns:
        float: Lương thực nhận (100% nếu Active, 50% nếu Benched).
    """
    if status == "Benched":
        return salary * 0.5
    return salary

def display_roster(roster_list: list) -> None:
    """
    Hiển thị danh sách toàn bộ đội hình thi đấu dưới dạng bảng.

    Args:
        roster_list (list): Danh sách chứa thông tin các tuyển thủ.
    """
    logger.info("Coach viewed the team roster.")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<22} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    for player in roster_list:
        try:
            player_id = player["player_id"]
            name = player["name"]
            role = player["role"]
            salary = player["salary"]
            status = player.get("status", "Unknown")

            display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
            print(f"{player_id:<8} | {display_name:<22} | {role:<15} | {salary:<12,.1f} | {status}")
        except KeyError as e:
            logger.error(f"Missing key while displaying roster: {e}")
            print(f"[Lỗi dữ liệu]: Tuyển thủ thiếu trường thông tin {e}")

def get_positive_float_input(prompt_message: str) -> float:
    """
    Yêu cầu người dùng nhập một giá trị số thực dương từ bàn phím.

    Args:
        prompt_message (str): Dòng tin nhắn thông báo nhập liệu.

    Returns:
        float: Số thực dương hợp lệ.
    """
    while True:
        raw_input = input(prompt_message).strip()
        try:
            value = float(raw_input)
            if value <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logger.warning("Failed to sign player - Invalid salary input")

def sign_player(roster_list: list) -> None:
    """
    Thực hiện chiêu mộ và thêm một tuyển thủ mới vào đội hình.

    Args:
        roster_list (list): Danh sách chứa thông tin các tuyển thủ.
    """
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logger.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    if not name or not role:
        print("Tên tuyển thủ và vị trí không được để trống.")
        return

    salary = get_positive_float_input("Nhập mức lương hàng tháng: ")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logger.info(f"Signed new player {name} with salary {salary:.1f}")

def update_player_status(roster_list: list) -> None:
    """
    Cập nhật mức lương hoặc trạng thái thi đấu của một tuyển thủ hiện có.

    Args:
        roster_list (list): Danh sách chứa thông tin các tuyển thủ.
    """
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    target_player = None
    for player in roster_list:
        if player.get("player_id") == player_id:
            target_player = player
            break

    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logger.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player.get('name')}")
    print(f"Vị trí: {target_player.get('role')}")
    print(f"Lương hiện tại: {target_player.get('salary'):,.1f}")
    print(f"Trạng thái hiện tại: {target_player.get('status', 'Unknown')}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()

    if choice == "1":
        new_salary = get_positive_float_input("Nhập mức lương mới: ")
        old_salary = target_player["salary"]
        target_player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
        logger.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        
        old_status = target_player.get("status", "Unknown")
        if status_choice == "1":
            target_player["status"] = "Active"
        elif status_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn trạng thái sai. Huỷ cập nhật.")
            return
            
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logger.info(f"Updated player {player_id} status from {old_status} to {target_player['status']}")
    else:
        print("Lựa chọn không hợp lệ.")

def generate_payroll_report(roster_list: list) -> None:
    """
    Xuất báo cáo tổng hợp và chi tiết quỹ lương nhân sự hàng tháng.

    Args:
        roster_list (list): Danh sách chứa thông tin các tuyển thủ.
    """
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    for player in roster_list:
        try:
            player_id = player["player_id"]
            name = player["name"]
            status = player["status"]
            salary = player["salary"]
            
            actual_salary = calculate_actual_salary(salary, status)
            total_payroll += actual_salary
            print(f"{player_id:<8} | {name:<15} | {status:<10} | {salary:<12,.1f} | {actual_salary:,.1f}")
        except KeyError as e:
            logger.error(f"Missing key while generating payroll report: {e}")
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            print("-" * 80)
            print("Tổng quỹ lương hàng tháng: 0.0")
            return

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logger.info(f"Generated monthly payroll report. Total: {total_payroll}")