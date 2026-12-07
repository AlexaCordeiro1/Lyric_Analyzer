# Will measure how long it takes to count N words with the HashTable vs dict vs collections.Counter, as N grows
# It will also measure how many probes the table needs at alpha 0.5 vs alpha 0.75

import time
import random
import string
from collections import Counter
import matplotlib.pyplot as plt
from hash_table import HashTable


def count_hashtable(words):
    t = HashTable()
    for w in words:
        t.increment(w)
    return t


def count_dict(words):
    d = {}
    for w in words:
        d[w] = d.get(w, 0) + 1
    return d


def count_counter(words):
    return Counter(words)


def make_words(n):
    random.seed(1)

    vocab = []
    for i in range(2000):
        length = random.randint(3, 8)
        for j in range(length):
            word = "".join(random.choice(string.ascii_lowercase))
        vocab.append(word)

    return random.choices(vocab, k = n)


def time_it(func, words):
    start = time.perf_counter()
    func(words)
    elapsed_time = time.perf_counter() - start
    return elapsed_time


def speed_test():
    sizes = [1000, 5000, 10000, 50000, 100000]
    time_hash = []
    time_dict = []
    time_counter = []

    for n in sizes:
        words = make_words(n)
        time_hash.append(time_it(count_hashtable, words))
        time_dict.append(time_it(count_dict, words))
        time_counter.append(time_it(count_counter, words))

        print(f"N = {n}:  HashTable {time_hash[-1]:.4f}s   "
              f"dict {time_dict[-1]:.4f}s   Counter {time_counter[-1]:.4f}s")

    return sizes, time_hash, time_dict, time_counter
        

def probe_test():
    words = []
    for i in range(5000):
        words.append("word" + str(i))

    alphas = [0.5, 0.75]
    probe_counts = []

    for alpha in alphas:
        t = HashTable(0, alpha)
        for w in words:
            t.insert(w,1)
        
        probe_counts.append(t.probes / len(words))
        print(f"alpha = {alpha}:  {t.probes} probes total,  "
              f"{t.probes / len(words):.3f} probes per word,  "
              f"final capacity {t.capacity}")

    return alphas, probe_counts

def make_charts(sizes, time_hash, dict_times, counter_times, alphas, probes):
    # Chart 1 - Speed
    plt.figure()
    plt.plot(sizes, time_hash, marker="o", label="My HashTable")
    plt.plot(sizes, dict_times, marker="o", label="My Dictionary")
    plt.plot(sizes, counter_times, marker="o", label="My Counter")

    plt.xlabel("Number of words (N)")
    plt.ylabel("Time (seconds)")
    plt.title("Speed Comparison between my HashTable, dictionary and counter")
    plt.legend()
    plt.tight_layout()
    plt.savefig("benchmark_speed.png")
    plt.close()

    #Chart 2 - Probes
    plt.figure()
    plt.bar([str(a)for a in alphas], probes)
    plt.xlabel("Maximum load factor (alpha)")
    plt.ylabel("Average probes per insert")
    plt.title("Linear probing: collisions at different load factors")
    plt.legend()
    plt.tight_layout()
    plt.savefig("benchmark_probes.png")
    plt.close()

if __name__ == "__main__":
    print("==== Speed test ====")
    sizes, ht_times, dict_times, counter_times = speed_test()

    print()
    print("==== Probe test ====")
    alphas, probes = probe_test()

    make_charts(sizes, ht_times, dict_times, counter_times, alphas, probes)
    print()
    print("Charts saved: benchmark_speed.png and benchmark_probes.png")