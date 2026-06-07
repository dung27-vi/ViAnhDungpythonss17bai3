import itertools

teams_list = []
match_schedule = []

def input_teams():
    """
    Chức năng 1: Nhập danh sách Đội tuyển.
    - Tách các đội bằng dấu phẩy (,).
    - Chuẩn hóa xóa khoảng trắng, viết hoa (.strip().upper()).
    - Bẫy 3: Loại bỏ các tên đội trùng lặp bằng cách sử dụng cấu trúc vòng lặp kiểm tra hoặc set.
    """
    global teams_list
    print("\n--- NHẬP DANH SÁCH ĐỘI TUYỂN ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    temp_list = [team.strip().upper() for team in raw_input.split(',') if team.strip()]
    
    unique_teams = []
    for team in temp_list:
        if team not in unique_teams:
            unique_teams.append(team)
        else:
            print(f"-> Phát hiện trùng lặp! Đã tự động loại bỏ đội: {team}")
            
    teams_list = unique_teams
    print(f"Đã ghi nhận {len(teams_list)} đội hợp lệ: {teams_list}")


def generate_schedule():
    """
    Chức năng 2: Tạo lịch thi đấu (Vòng tròn một lượt).
    - Bẫy 1: Cảnh báo nếu số lượng đội < 2.
    - Sử dụng itertools.combinations để ghép cặp.
    - Lưu lịch thi đấu vào biến match_schedule toàn cục dưới dạng 'ĐỘI A vs ĐỘI B'.
    """
    global teams_list, match_schedule
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
    
    pairs = list(itertools.combinations(teams_list, 2))
    
    match_schedule = [f"{team1} vs {team2}" for team1, team2 in pairs]
    
    for index, match in enumerate(match_schedule, 1):
        print(f"{index}. {match}")
        
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


def generate_match_ids():
    """
    Chức năng 3: Tạo mã trận đấu tự động.
    - Bẫy 2: Chặn lại nếu danh sách match_schedule đang rỗng.
    - Tách tên 2 đội bằng .split(' vs ').
    - Cắt chuỗi lấy 3 ký tự đầu, lấp đầy bằng chữ 'X' nếu ngắn hơn bằng cú pháp {:X<3}.
    - Đánh số thứ tự trận đấu bằng cú pháp {:02d}.
    """
    global match_schedule
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    for index, match in enumerate(match_schedule, 1):
        team1, team2 = match.split(' vs ')
        
        code_team1 = f"{team1[:3]:X<3}"
        code_team2 = f"{team2[:3]:X<3}"
        
        match_num = f"{index:02d}"
        
        match_id = f"M{match_num}-{code_team1}-{code_team2}"
        
        print(f"Trận {index} ({match}) -> ID: {match_id}")


def start_matchmaker_system():
    """
    Hàm điều hướng và quản lý luồng menu chính của chương trình.
    """
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            input_teams()
        elif choice == '2':
            generate_schedule()
        elif choice == '3':
            generate_match_ids()
        elif choice == '4':
            print("Đóng hệ thống thành công. Hẹn gặp lại tại giải đấu!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 4.")

if __name__ == "__main__":
    start_matchmaker_system()