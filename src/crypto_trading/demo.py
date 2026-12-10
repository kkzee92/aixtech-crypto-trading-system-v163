"""Demo runner for paper-only crypto trading info system v163."""
import pandas as pd
import numpy as np
from .strategies import generate_signals
from .security import (redact_sensitive, hmac_sign, simulate_merkle, compute_entropy, 
                       add_dp_noise, audit_log_entry, simulated_policy_check, simulate_circuit_status)

def generate_synthetic_data(n: int = 200, seed: int = 42) -> pd.DataFrame:
    np.random.seed(seed)
    prices = 100 + np.cumsum(np.random.randn(n) * 0.5)
    high = prices + np.abs(np.random.randn(n) * 0.3)
    low = prices - np.abs(np.random.randn(n) * 0.3)
    volume = np.random.randint(1000, 10000, n)
    open_ = prices + np.random.randn(n) * 0.1
    return pd.DataFrame({
        "open": open_,
        "high": high,
        "low": low,
        "close": prices,
        "volume": volume
    })

def main():
    print("AIxTech Crypto Trading System v163 - Paper-only Demo")
    print("Disclaimer: Research only. No live trading.")
    print(redact_sensitive("Demo with api_key=secret123, wallet=0x1234567890abcdef1234567890abcdef12345678, seed=word1 word2 ... and email=test@example.com, aws_key=AKIAIOSFODNN7EXAMPLE, sk-abc123def456, btc=1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa, telegram=123456789:ABC-DEF1234ghIkl-zyx57W2v1u123ew11, ghp_abc123"))
    if not simulated_policy_check("generate_signal", {}):
        print("Policy blocked action")
        return
    df = generate_synthetic_data()
    summary = f"synthetic_n={len(df)}_seed=42"
    print(f"Data integrity sim (Merkle): {simulate_merkle([summary])}")
    print(f"Entropy of summary: {compute_entropy(summary.encode()):.2f}")
    print(f"HMAC demo: {hmac_sign(summary)[:16]}...")
    print(f"DP noise example on price: {add_dp_noise(100.0, epsilon=0.5):.2f}")
    print(audit_log_entry("demo_run", "synthetic data processed"))
    print(f"Circuit status: {simulate_circuit_status()}")
    for ac in ["major", "defi", "high_vol", "stable", "perp"]:
        sigs = generate_signals(df, asset_class=ac)
        print(f"Asset class {ac}: {sigs[0] if sigs else 'No signal'}")
    # Simulate anomaly
    print(audit_log_entry("anomaly_detected", "volume-price divergence high"))
    print(f"Circuit after anomaly: {simulate_circuit_status()}")

if __name__ == "__main__":
    main()
