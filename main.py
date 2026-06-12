import logging

logging.basicConfig(filename='roster_app.log', level=logging.INFO,
                    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S')

def calculate_actual_pay(player):
    """Tính lương thực nhận dựa trên trạng thái."""
    salary = player.get("salary", 0)
    return salary if player.get("status") == "Active" else salary * 0.5

def display_roster(roster):
    if not roster:
        print("Đội hình hiện đang trống.")
        return
    print("-" * 80)
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    for p in roster:
        name = f"{p['name']} [DỰ BỊ]" if p.get("status") == "Benched" else p['name']
        print(f"{p['player_id']:<8} | {name:<20} | {p['role']:<15} | {p['salary']:,.1f} | {p['status']}")
    logging.info("Coach viewed the team roster.")

def sign_player(roster):
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    if any(p['player_id'] == player_id for p in roster):
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return

    try:
        name = input("Nhập tên tuyển thủ: ")
        role = input("Nhập vị trí thi đấu: ")
        salary = float(input("Nhập mức lương hàng tháng: "))
        if salary <= 0: raise ValueError
        
        roster.append({"player_id": player_id, "name": name, "role": role, "salary": salary, "status": "Active"})
        print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
        logging.info(f"Signed new player {name} with salary {salary}")
    except ValueError:
        print("Lương phải là số dương. Vui lòng nhập lại.")
        logging.warning("Failed to sign player - Invalid salary input")

