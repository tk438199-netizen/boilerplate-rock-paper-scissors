def player(prev_play, opponent_history=[], my_history=[]):
    if not prev_play:
        opponent_history.clear()
        my_history.clear()
    else:
        opponent_history.append(prev_play)

    if len(opponent_history) < 5:
        my_history.append("R")
        return "R"

    pattern = opponent_history[-3:]
    counts = {"R": 0, "P": 0, "S": 0}

    for i in range(len(opponent_history) - 3):
        if opponent_history[i:i + 3] == pattern:
            next_move = opponent_history[i + 3]
            counts[next_move] += 1

    if max(counts.values()) > 0:
        predicted = max(counts, key=counts.get)
    else:
        predicted = opponent_history[-1]

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    last_my_move = my_history[-1]
    next_counts = {"R": 0, "P": 0, "S": 0}

    for i in range(len(my_history) - 1):
        if my_history[i] == last_my_move:
            next_counts[my_history[i + 1]] += 1

    likely_my_next = max(next_counts, key=next_counts.get)
    anti_abbey_move = counter[counter[likely_my_next]]

    pattern_move = counter[predicted]

    if max(counts.values()) <= 2:
        move = anti_abbey_move
    else:
        move = pattern_move

    my_history.append(move)
    return move