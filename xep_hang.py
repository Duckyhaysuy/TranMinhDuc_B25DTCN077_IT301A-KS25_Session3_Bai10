import random


def make_players():
    return [
        ["ShadowFox", 2350],
        ["KiraVN", 2350],
        ["Tí Nị", 2100],
        ["Bông", 1980],
        ["Zed99", 1980],
        ["MèoMun", 1520],
    ]


def make_big_players(count):
    generator = random.Random(42 + count)
    return [
        [f"Player{i}", generator.randint(0, 10000)]
        for i in range(count)
    ]


def top_slow(players, count):
    return sorted(players, key=lambda player: player[1], reverse=True)[:count]


def rank_slow(players, name):
    rank_table = []
    for index, player in enumerate(players):
        rank = 1
        for other_index, other_player in enumerate(players):
            if other_player[1] > player[1] or (
                other_player[1] == player[1] and other_index < index
            ):
                rank += 1
        rank_table.append((rank, player))

    wanted_name = name.casefold()
    for rank, player in rank_table:
        if player[0].casefold() == wanted_name:
            return rank, len(players), player[1]
    return None


def top_fast(players, count):
    if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
        raise ValueError("Số người phải là số nguyên dương.")
    return sorted(players, key=lambda player: player[1], reverse=True)[:count]


def rank_fast(players, name):
    if not isinstance(name, str):
        return None

    wanted_name = name.casefold()
    player_index = -1
    for index, player in enumerate(players):
        if player[0].casefold() == wanted_name:
            player_index = index
            break

    if player_index == -1:
        return None

    player_score = players[player_index][1]
    players_ahead = 0
    for index, player in enumerate(players):
        if player[1] > player_score or (
            player[1] == player_score and index < player_index
        ):
            players_ahead += 1

    return players_ahead + 1, len(players), player_score


def update_score(players, name, match_points):
    if not isinstance(match_points, int) or isinstance(match_points, bool):
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100.")
    if match_points < -100 or match_points > 100:
        raise ValueError("Điểm trận phải từ -100 đến 100.")

    wanted_name = name.casefold()
    for player in players:
        if player[0].casefold() == wanted_name:
            player[1] = max(0, player[1] + match_points)
            rank, total, score = rank_fast(players, player[0])
            return player[0], score, rank, total

    raise ValueError(f"Không tìm thấy người chơi: {name}.")


def benchmark():
    import statistics
    import timeit

    results = []
    previous_slow = None
    previous_fast = None
    for count in (500, 1000, 2000):
        players = make_big_players(count)
        name = players[-1][0]
        slow_samples = timeit.repeat(
            lambda: rank_slow(players, name), repeat=3, number=1
        )
        fast_samples = timeit.repeat(
            lambda: rank_fast(players, name), repeat=3, number=1
        )
        slow_ms = statistics.median(slow_samples) * 1000
        fast_ms = statistics.median(fast_samples) * 1000
        slow_ratio = None if previous_slow is None else slow_ms / previous_slow
        fast_ratio = None if previous_fast is None else fast_ms / previous_fast
        results.append((count, slow_ms, fast_ms, slow_ratio, fast_ratio))
        previous_slow = slow_ms
        previous_fast = fast_ms

    return results
