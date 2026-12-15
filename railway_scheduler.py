"""
Railway Platform Scheduling System
----------------------------------
Data structures used:
  * Queue (deque)         -> trains in order of arrival (the timetable)
  * Priority Queue (heap) -> trains waiting for a free platform;
                             higher-priority trains get a platform first.

Priority: 1 = Express (highest), 2 = Passenger, 3 = Freight (lowest)
Ties are broken by arrival time (first come, first served).
"""

import heapq
from collections import deque

PRIORITY_NAMES = {1: "Express", 2: "Passenger", 3: "Freight"}


class Train:
    def __init__(self, name, arrival, priority, halt):
        self.name = name
        self.arrival = arrival      # minute the train reaches the station
        self.priority = priority    # 1 = highest
        self.halt = halt            # minutes it needs to occupy a platform

    def __repr__(self):
        return f"{self.name} ({PRIORITY_NAMES[self.priority]})"


class Station:
    def __init__(self, num_platforms):
        self.free_at = [0] * num_platforms   # time each platform becomes free
        self.platform_train = [None] * num_platforms
        self.incoming = deque()              # QUEUE
        self.waiting = []                    # PRIORITY QUEUE (min-heap)

    def add_train(self, train):
        self.incoming.append(train)

    def run(self):
        # Make sure trains arrive in time order
        self.incoming = deque(sorted(self.incoming, key=lambda t: t.arrival))
        time = 0
        counter = 0  # tie-breaker so heap never compares Train objects

        while self.incoming or self.waiting or any(self.platform_train):
            # 1. Trains whose halt is over leave their platform
            for p in range(len(self.free_at)):
                if self.platform_train[p] and self.free_at[p] <= time:
                    print(f"[t={time:>3}] {self.platform_train[p]} departs Platform {p + 1}")
                    self.platform_train[p] = None

            # 2. Newly arrived trains move from the queue to the priority queue
            while self.incoming and self.incoming[0].arrival <= time:
                t = self.incoming.popleft()
                heapq.heappush(self.waiting, (t.priority, t.arrival, counter, t))
                counter += 1
                print(f"[t={time:>3}] {t} arrives and waits")

            # 3. Assign free platforms to the highest-priority waiting trains
            for p in range(len(self.free_at)):
                if self.platform_train[p] is None and self.waiting:
                    _, _, _, t = heapq.heappop(self.waiting)
                    self.platform_train[p] = t
                    self.free_at[p] = time + t.halt
                    wait = time - t.arrival
                    print(f"[t={time:>3}] {t} -> Platform {p + 1} "
                          f"(waited {wait} min, leaves at t={self.free_at[p]})")

            time += 1

        print(f"\nAll trains handled. Finished at t={time - 1}.")


if __name__ == "__main__":
    station = Station(num_platforms=2)

    # name, arrival time, priority, halt time
    station.add_train(Train("Freight-101", 0, 3, 5))
    station.add_train(Train("Local-202",   1, 2, 4))
    station.add_train(Train("Rajdhani",    2, 1, 3))
    station.add_train(Train("Freight-102", 2, 3, 5))
    station.add_train(Train("Express-303", 3, 1, 3))
    station.add_train(Train("Local-204",   4, 2, 4))

    station.run()
