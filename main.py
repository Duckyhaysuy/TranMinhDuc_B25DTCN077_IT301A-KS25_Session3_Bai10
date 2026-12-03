from xep_hang import benchmark, make_players, rank_fast, top_fast, update_score


def print_menu():
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def show_top(players):
    try:
        count = int(input("Số người: ").strip())
        ordered_players = top_fast(players, count)
    except ValueError:
        print("Số người phải là số nguyên dương.")
        return

    for rank, player in enumerate(ordered_players, start=1):
        print(f"{rank}. {player[0]} - {player[1]} điểm")


def change_player_score(players):
    name = input("Tên người chơi: ").strip()
    raw_points = input("Điểm trận (+/-): ").strip()
    try:
        points = int(raw_points)
    except ValueError:
        print("Điểm trận phải là số nguyên từ -100 đến 100.")
        return

    try:
        player_name, score, rank, total = update_score(players, name, points)
    except ValueError as error:
        print(str(error))
        return

    print(f"{player_name} có {score} điểm, hạng {rank}/{total}.")


def show_rank(players):
    name = input("Tên người chơi: ").strip()
    result = rank_fast(players, name)
    if result is None:
        print(f"Không tìm thấy người chơi: {name}.")
        return

    rank, total, score = result
    player_name = next(
        player[0] for player in players if player[0].casefold() == name.casefold()
    )
    print(f"Hạng của {player_name}: {rank}/{total} ({score} điểm).")


def show_benchmark():
    print("n | bản cũ (ms) | bản mới (ms)")
    for count, slow_ms, fast_ms, slow_ratio, fast_ratio in benchmark():
        slow_growth = "" if slow_ratio is None else f" (x{slow_ratio:.1f})"
        fast_growth = "" if fast_ratio is None else f" (x{fast_ratio:.1f})"
        print(
            f"{count} | {slow_ms:.2f}{slow_growth} | "
            f"{fast_ms:.2f}{fast_growth}"
        )


def run():
    players = make_players()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_top(players)
        elif choice == "2":
            change_player_score(players)
        elif choice == "3":
            show_rank(players)
        elif choice == "4":
            show_benchmark()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()
