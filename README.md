# Railway Platform Scheduling System

A minimal Python simulation of how a railway station assigns trains to platforms, built with a **Queue** and a **Priority Queue**.

## How it works

- **Queue (`deque`)**: the timetable. Trains are stored in the order they arrive.
- **Priority Queue (`heapq`)**: the waiting area. Trains that have arrived but have no platform wait here. The most important train is always served first.

| Priority | Train type |
|----------|------------|
| 1 | Express (highest) |
| 2 | Passenger |
| 3 | Freight (lowest) |

Trains with the same priority are served first-come, first-served.

Each simulated minute:

1. Trains that finished their halt depart and free their platform.
2. Newly arrived trains move from the queue into the priority queue.
3. Each free platform takes the top train from the priority queue.

Push and pop on the heap are O(log n).

## Run

Requires Python 3.7+. No dependencies.

```
python railway_scheduler.py
```

## Sample output

```
[t=  0] Freight-101 (Freight) arrives and waits
[t=  0] Freight-101 (Freight) -> Platform 1 (waited 0 min, leaves at t=5)
...
[t=  5] Rajdhani (Express) -> Platform 1 (waited 3 min, leaves at t=8)
[t=  5] Express-303 (Express) -> Platform 2 (waited 2 min, leaves at t=8)
...
All trains handled. Finished at t=13.
```

## Customize

Edit the bottom of `railway_scheduler.py`:

```python
station = Station(num_platforms=2)
station.add_train(Train("Rajdhani", arrival=2, priority=1, halt=3))
```

## Limitations and ideas

- Low-priority trains can starve under heavy Express traffic (fix: aging).
- Possible extensions: platform length limits, delays, live display.

## License

MIT
