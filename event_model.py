"""Synthetic demand sensitivity calculator, not a transit forecast.
Python 3 standard library only. No network, accounts or paid services.
Run python3 event_model.py; outputs are written under outputs/.
"""
import csv
from pathlib import Path


def required_flow(passengers, minutes):
    """Required average passengers per minute, not station/train capacity."""
    if passengers < 0 or minutes <= 0:
        raise ValueError('Passengers must be nonnegative; minutes must be positive.')
    return passengers / minutes


def main():
    here = Path(__file__).resolve().parent
    with (here / 'event_scenarios.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        demand = int(row['synthetic_passengers'])
        window = int(row['clearance_minutes'])
        results.append({**row, 'required_average_per_minute': round(required_flow(demand, window), 2)})
    output = here / 'outputs'
    output.mkdir(exist_ok=True)
    with (output / 'event_results.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(results[0]))
        w.writeheader()
        w.writerows(results)
    print('SYNTHETIC INPUTS. Average flow does not prove feasibility or safe capacity.')
    for row in results:
        print(row['scenario'], row['required_average_per_minute'], 'passengers/minute')
    print('Saved outputs/event_results.csv')


if __name__ == '__main__':
    main()
