import random
import statistics
import timeit


def make_cases(count=200000):
    generator = random.Random(3011)
    random_values = [generator.random() for _ in range(count)]
    sorted_values = sorted(random_values)
    reversed_values = sorted_values[::-1]
    almost_sorted_values = sorted_values.copy()

    swap_count = count // 100
    for _ in range(swap_count):
        first = generator.randrange(count)
        second = generator.randrange(count)
        almost_sorted_values[first], almost_sorted_values[second] = (
            almost_sorted_values[second],
            almost_sorted_values[first],
        )

    return {
        "ngẫu nhiên": random_values,
        "đã xếp": sorted_values,
        "xếp ngược": reversed_values,
        "đảo khoảng 1% vị trí": almost_sorted_values,
    }


def measure_sort(values):
    samples = timeit.repeat(lambda: sorted(values), repeat=5, number=1)
    return statistics.median(samples) * 1000


def show_stability_example():
    players = [
        ["ShadowFox", 2350],
        ["KiraVN", 2350],
        ["Tí Nị", 2100],
    ]
    ordered_players = sorted(
        players, key=lambda player: player[1], reverse=True
    )
    print("Ví dụ sắp xếp ổn định khi bằng điểm:")
    for player in ordered_players:
        print(f"{player[0]} - {player[1]} điểm")


def run():
    print("Sắp xếp 200.000 số bằng sorted (thời gian trung vị, ms)")
    for case_name, values in make_cases().items():
        print(f"{case_name}: {measure_sort(values):.2f}")
    show_stability_example()


if __name__ == "__main__":
    run()
