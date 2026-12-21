import random
import matplotlib.pyplot as plt


def flip_coin() -> dict[int, float]:
    num_trials = 10000
    counts = {heads: 0 for heads in range(11)}

    for _ in range(num_trials):
        heads_dropped = sum(random.choice([0, 1]) for _ in range(10))
        counts[heads_dropped] += 1

    return {
        heads: round((count / num_trials) * 100, 2)
        for heads, count in counts.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()
    plt.plot(list(distribution.keys()), list(distribution.values()))
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xlim(0, 10)
    plt.ylim(0, 100)
    plt.show()
