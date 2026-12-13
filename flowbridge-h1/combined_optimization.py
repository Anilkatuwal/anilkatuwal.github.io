"""FLOWBRIDGE follow-up: FIFO recurrence for the original four-station model.
No external dependencies. All times in seconds; same seeds as original SimPy.
This is equivalent only for the specified single-server FIFO line with no overtaking,
no finite station buffers, no breakdowns, and a fixed carrier return time.
"""
import csv
import random
import statistics as st
from pathlib import Path

H = 20 * 8 * 3600
SHIFTS = 20
RETURN = 40
REPS = 30
OUT = Path(__file__).resolve().parent


def arrivals(seed):
    rng = random.Random(seed)
    t = 0.0
    data = []
    while True:
        t += rng.expovariate(1 / 135)
        if t >= H:
            return data
        data.append(t)


def run(arr, seed, assembly, carriers, handling=20, fastening=65):
    rng = random.Random(seed + 100000)
    free = [0.0] * 4
    busy = [0.0] * 4
    done_times = []
    lead = []
    wait = []
    carrier_wait = []
    wip_area = 0.0
    queue_area = 0.0
    carrier_area = 0.0
    admitted = 0
    for i, t in enumerate(arr):
        admit = t
        if carriers and i >= carriers:
            admit = max(t, done_times[i-carriers] + RETURN)
        end = admit
        for k, nominal in enumerate((assembly, fastening, 80, 45)):
            duration = rng.triangular(nominal * .8, nominal * 1.2, nominal) + handling
            start = max(end, free[k])
            end = start + duration
            free[k] = end
            busy[k] += max(0.0, min(H, end) - min(H, start))
        done_times.append(end)
        queue_area += max(0.0, min(H, admit) - t)
        if admit < H:
            admitted += 1
            wip_area += min(end, H) - admit
            if carriers:
                carrier_area += min(end + RETURN, H) - admit
        if end < H:
            lead.append((end-t)/60)
            # Waiting is lead minus sampled service; queue wait computed via service totals below.
            carrier_wait.append((admit-t)/60)
    return {
        'orders': len(arr), 'completed': len(lead), 'output_per_shift': len(lead)/SHIFTS,
        'lead_time_min': st.mean(lead) if lead else 0,
        'carrier_wait_min': st.mean(carrier_wait) if carrier_wait else 0,
        'average_active_wip': wip_area/H,
        'average_external_queue': queue_area/H,
        'average_total_unfinished': (wip_area+queue_area)/H,
        'unfinished_orders': len(arr)-len(lead),
        'waiting_for_carrier_at_end': len(arr)-admitted,
        'assembly_utilization_pct': 100*busy[0]/H,
        'carrier_utilization_pct': 100*carrier_area/(H*carriers) if carriers else 0,
    }


def main():
    inputs = [(seed, arrivals(seed)) for seed in range(1000, 1000+REPS)]
    rows = []
    for a in (120, 110, 100, 90):
        for c in (2, 3, 4, 5, 6, 8, 10):
            reps = [run(arr, seed, a, c) for seed, arr in inputs]
            row = {'assembly_time_s': a, 'carriers': c}
            row.update({k: st.mean(r[k] for r in reps) for k in reps[0]})
            row['output_ci95_halfwidth'] = 2.045*st.stdev(r['output_per_shift'] for r in reps)/(REPS**.5)
            rows.append(row)
            print(f"Assembly {a:3d}s, carriers {c:2d}: {row['output_per_shift']:.2f}/shift, lead {row['lead_time_min']:.2f} min")
    path = OUT / '04_combined_optimization.csv'
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    print('Saved', path)

if __name__ == '__main__':
    main()
