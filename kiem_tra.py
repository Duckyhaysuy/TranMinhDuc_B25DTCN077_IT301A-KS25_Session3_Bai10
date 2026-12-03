import copy
import random
import subprocess
import sys
import time
from pathlib import Path
from unittest.mock import patch

import xep_hang
from xep_hang import (
    make_big_players,
    make_players,
    rank_fast,
    rank_slow,
    top_fast,
    top_slow,
    update_score,
)


def check_sample_and_ties():
    players = make_players()
    assert top_fast(players, 2) == top_slow(players, 2)
    assert rank_fast(players, "kiravn") == (2, 6, 2350)
    assert top_fast(players, 6)[0][0] == "ShadowFox"
    assert top_fast(players, 6)[1][0] == "KiraVN"


def check_random_lists():
    generator = random.Random(10)
    for _ in range(200):
        players = [
            [f"Player{index}", generator.randrange(5)]
            for index in range(generator.randrange(0, 60))
        ]
        count = generator.randrange(1, 80)
        assert top_fast(players, count) == top_slow(players, count)
        for player in players:
            assert rank_fast(players, player[0]) == rank_slow(
                players, player[0]
            )


def check_empty_and_large_top():
    assert top_fast([], 4) == []
    assert top_fast(make_players(), 99) == top_slow(make_players(), 99)
    for invalid_count in (0, -1, "2", 1.5):
        try:
            top_fast(make_players(), invalid_count)
        except ValueError:
            pass
        else:
            raise AssertionError(f"không từ chối k={invalid_count!r}")


def check_no_sort_or_input_mutation():
    players = make_players()
    original = copy.deepcopy(players)
    with patch("builtins.sorted", side_effect=AssertionError):
        assert rank_fast(players, "ShadowFox") == (1, 6, 2350)
    assert players == original
    top_fast(players, 3)
    assert players == original


def check_update_and_validation():
    players = [["A", 10], ["B", 8]]
    assert update_score(players, "a", -100) == ("A", 0, 2, 2)
    assert players == [["A", 0], ["B", 8]]
    assert update_score(players, "b", 25) == ("B", 33, 1, 2)
    for invalid_points in (-101, 101, "5", 2.5):
        try:
            update_score(players, "A", invalid_points)
        except ValueError:
            pass
        else:
            raise AssertionError(f"không từ chối điểm {invalid_points!r}")
    try:
        update_score(players, "missing", 1)
    except ValueError:
        pass
    else:
        raise AssertionError("chấp nhận tên không tồn tại")


def check_large_rank_time():
    players = make_big_players(200000)
    started = time.perf_counter()
    result = rank_fast(players, players[-1][0])
    elapsed = time.perf_counter() - started
    assert result is not None
    assert elapsed < 2, f"200.000 người mất {elapsed:.3f} giây"


def check_benchmark_rows():
    results = xep_hang.benchmark()
    assert [row[0] for row in results] == [500, 1000, 2000]
    assert all(row[1] > 0 and row[2] > 0 for row in results)


def check_menu_run():
    folder = Path(__file__).resolve().parent
    user_input = "\n".join(
        [
            "1", "6",
            "2", "khongco", "+10",
            "2", "zed99", "-101",
            "2", "zed99", "abc",
            "3", "kiravn",
            "1", "abc",
            "9",
            "5",
            "",
        ]
    )
    completed = subprocess.run(
        [sys.executable, str(folder / "main.py")],
        input=user_input,
        text=True,
        capture_output=True,
        cwd=folder,
        timeout=20,
        check=True,
    )
    output = completed.stdout
    expected_messages = (
        "1. ShadowFox - 2350 điểm",
        "Không tìm thấy người chơi: khongco.",
        "Điểm trận phải từ -100 đến 100.",
        "Điểm trận phải là số nguyên từ -100 đến 100.",
        "Hạng của KiraVN: 2/6 (2350 điểm).",
        "Số người phải là số nguyên dương.",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Đã khóa bảng xếp hạng. GG!",
    )
    for message in expected_messages:
        assert message in output, f"thiếu thông báo: {message}"


CHECKS = [
    ("dữ liệu mẫu và thứ tự bằng điểm", check_sample_and_ties),
    ("đối chiếu 200 danh sách ngẫu nhiên", check_random_lists),
    ("danh sách rỗng, top vượt số người và k sai", check_empty_and_large_top),
    ("rank không sắp xếp, không sửa đăng ký", check_no_sort_or_input_mutation),
    ("cập nhật điểm, chặn dữ liệu sai, không âm", check_update_and_validation),
    ("200.000 người trong dưới 2 giây", check_large_rank_time),
    ("đo đủ ba kích thước", check_benchmark_rows),
    ("chạy menu và kiểm tra thông báo", check_menu_run),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except AssertionError as error:
            print("CHƯA ĐẠT |", name, "-", error)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
