import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def calculate_yield(df):
    """Calculate overall yield percentage"""
    total = len(df)
    passed = df['pass_fail'].sum()
    failed = total - passed
    yield_pct = (passed / total) * 100
    return {
        'total': int(total),
        'passed': int(passed),
        'failed': int(failed),
        'yield_pct': round(yield_pct, 2)
    }

def calculate_cpk(data, usl, lsl):
    """
    Cpk = Process Capability Index
    Measures how well a process fits within spec limits
    Cpk > 1.33 = Good process
    Cpk > 1.67 = Excellent process
    Cpk < 1.00 = Process needs improvement
    """
    mean = np.mean(data)
    std  = np.std(data)

    if std == 0:
        return 999.0

    cpu = (usl - mean) / (3 * std)   # upper capability
    cpl = (mean - lsl) / (3 * std)   # lower capability
    cpk = min(cpu, cpl)              # worst case
    return round(cpk, 3)

def get_statistics(df):
    """Calculate statistics for each parameter"""
    params = {
        'voltage_core': {'usl': 1.90, 'lsl': 1.70, 'unit': 'V',   'target': 1.80},
        'current_idle': {'usl': 40.0, 'lsl': 0.0,  'unit': 'mA',  'target': 25.0},
        'freq_max':     {'usl': 9999, 'lsl': 2000, 'unit': 'MHz', 'target': 2400},
        'temp_rise':    {'usl': 55.0, 'lsl': 0.0,  'unit': '°C',  'target': 35.0},
    }

    stats = []
    for param, limits in params.items():
        data = df[param]
        cpk  = calculate_cpk(data, limits['usl'], limits['lsl'])
        stats.append({
            'parameter': param,
            'unit':      limits['unit'],
            'target':    limits['target'],
            'mean':      round(float(data.mean()), 3),
            'std':       round(float(data.std()),  3),
            'min':       round(float(data.min()),  3),
            'max':       round(float(data.max()),  3),
            'usl':       limits['usl'],
            'lsl':       limits['lsl'],
            'cpk':       cpk,
            'cpk_status': 'Excellent' if cpk >= 1.67 else
                          'Good'      if cpk >= 1.33 else
                          'Marginal'  if cpk >= 1.00 else
                          'Poor'
        })
    return stats

def detect_outliers(df):
    """
    Use ML (Isolation Forest) to detect outlier chips
    Isolation Forest = unsupervised anomaly detection
    Perfect for finding unusual chips in test data
    """
    features = ['voltage_core', 'current_idle', 'freq_max', 'temp_rise']
    X = df[features].values

    # Normalize the data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Train Isolation Forest
    # contamination = expected % of outliers (we know ~6%)
    clf = IsolationForest(contamination=0.06, random_state=42)
    predictions = clf.fit_predict(X_scaled)

    # -1 = outlier, 1 = normal
    df = df.copy()
    df['ml_outlier'] = (predictions == -1).astype(int)

    outliers = df[df['ml_outlier'] == 1][
        ['chip_id', 'voltage_core', 'current_idle',
         'freq_max', 'temp_rise', 'pass_fail']
    ]

    return {
        'total_outliers': int(df['ml_outlier'].sum()),
        'outlier_pct': round(df['ml_outlier'].mean() * 100, 1),
        'outliers': outliers.to_dict(orient='records')
    }

def get_wafer_map(df):
    """Prepare wafer map data for heatmap visualization"""
    wafer = df[['die_x', 'die_y', 'pass_fail', 'chip_id']].copy()
    return wafer.to_dict(orient='records')

def get_fail_distribution(df):
    """Get count of failures by parameter"""
    failed = df[df['pass_fail'] == 0]
    reasons = {
        'voltage_out_of_spec': int(
            ((df['voltage_core'] < 1.70) | (df['voltage_core'] > 1.90)).sum()
        ),
        'high_current':   int((df['current_idle'] > 40.0).sum()),
        'low_frequency':  int((df['freq_max'] < 2000).sum()),
        'high_temp':      int((df['temp_rise'] > 55.0).sum()),
    }
    return reasons


if __name__ == '__main__':
    df = pd.read_csv('test_data.csv')

    print("=== YIELD ===")
    print(calculate_yield(df))

    print("\n=== STATISTICS ===")
    for s in get_statistics(df):
        print(f"{s['parameter']}: mean={s['mean']}, Cpk={s['cpk']} ({s['cpk_status']})")

    print("\n=== OUTLIERS ===")
    outliers = detect_outliers(df)
    print(f"Found {outliers['total_outliers']} outliers ({outliers['outlier_pct']}%)")