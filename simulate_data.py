import pandas as pd
import numpy as np
import random

def simulate_wafer_data(num_chips=500, seed=42):
    """
    Simulates realistic semiconductor test data.
    Each chip has:
    - chip_id: unique ID
    - voltage_core: core voltage measurement
    - current_idle: idle current draw
    - freq_max: maximum operating frequency
    - temp_rise: temperature rise under load
    - die_x, die_y: position on wafer
    - pass_fail: 1 = pass, 0 = fail
    """
    np.random.seed(seed)

    chip_ids = [f"CHIP_{i:04d}" for i in range(1, num_chips + 1)]

    # Simulate measurements with realistic distributions
    # Most chips are normal, some are outliers
    voltage_core  = np.random.normal(1.80, 0.05, num_chips)   # target: 1.80V
    current_idle  = np.random.normal(25.0, 3.0,  num_chips)   # target: 25mA
    freq_max      = np.random.normal(2400, 80,   num_chips)   # target: 2400MHz
    temp_rise     = np.random.normal(35.0, 4.0,  num_chips)   # target: 35°C

    # Inject some outliers (bad chips)
    outlier_idx = random.sample(range(num_chips), 30)
    for idx in outlier_idx:
        voltage_core[idx]  += np.random.choice([-0.3, 0.3])
        current_idle[idx]  += np.random.choice([-15, 20])
        freq_max[idx]      -= np.random.uniform(200, 500)
        temp_rise[idx]     += np.random.uniform(10, 25)

    # Wafer grid position (20x25 grid)
    die_x = [(i % 20) + 1 for i in range(num_chips)]
    die_y = [(i // 20) + 1 for i in range(num_chips)]

    # Pass/fail based on specs
    # Specs: voltage 1.7-1.9V, current <40mA, freq >2000MHz, temp <55°C
    pass_fail = (
        (voltage_core >= 1.70) & (voltage_core <= 1.90) &
        (current_idle <= 40.0) &
        (freq_max     >= 2000) &
        (temp_rise    <= 55.0)
    ).astype(int)

    df = pd.DataFrame({
        'chip_id':      chip_ids,
        'voltage_core': voltage_core.round(3),
        'current_idle': current_idle.round(2),
        'freq_max':     freq_max.round(1),
        'temp_rise':    temp_rise.round(2),
        'die_x':        die_x,
        'die_y':        die_y,
        'pass_fail':    pass_fail
    })

    return df


if __name__ == '__main__':
    df = simulate_wafer_data()
    df.to_csv('test_data.csv', index=False)
    print(f"Generated {len(df)} chip records")
    print(f"Yield: {df['pass_fail'].mean() * 100:.1f}%")
    print(df.head())