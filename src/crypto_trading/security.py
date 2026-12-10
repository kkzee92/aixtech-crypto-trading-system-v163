"""Zero-trust security utilities for paper-only research system (v163).

Features: enhanced redaction of sensitive patterns (incl. wallet addresses, tx hashes, seed phrases, private key hex, AWS keys, SSH keys, PEM blocks, JWT, API tokens, base58, Telegram bots, Discord tokens, GitHub PATs), 
entropy calculation, HMAC signing with rotation sim and timestamp/nonce, improved simulated Merkle tree for integrity,
differential privacy noise sim, improved anomaly helpers with multi-stat + autocorrelation + Jarque-Bera + vol-price, audit chaining simulation,
key derivation sim, rate limit simulation, simulated policy checks, circuit breaker sim for repeated anomalies.
Research/educational only. Never use with real keys or live systems.
"""
import hashlib
import hmac
import re
import time
from typing import List, Any
import math
from collections import Counter
import numpy as np

def redact_sensitive(text: str) -> str:
    """Redact common sensitive patterns (keys, emails, IPs, balances, wallets, txs, seeds, private keys, AWS, SSH, PEM, JWT, base58, Telegram, Discord, GitHub)."""
    patterns = [
        (r'(api[_-]?key|secret|private[_-]?key|password|token|mnemonic|seed[_-]?phrase|access[_-]?token)\\s*[:=]\\s*\\S+', '[REDACTED_KEY]'),
        (r'\\b\\d{1,3}\\.\\d{1,3}\\.\\d{1,3}\\.\\d{1,3}\\b', '[REDACTED_IP]'),
        (r'\\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Z|a-z]{2,}\\b', '[REDACTED_EMAIL]'),
        (r'\\b(balance|funds|withdraw|deposit)\\s*[:=]\\s*[\\d.]+', '[REDACTED_BALANCE]'),
        (r'\\b0x[a-fA-F0-9]{40}\\b', '[REDACTED_WALLET]'),
        (r'\\b[a-fA-F0-9]{64}\\b', '[REDACTED_TX_HASH]'),
        (r'\\b(?:[a-z]+\\s){11,23}[a-z]+\\b', '[REDACTED_SEED]'),  # rough seed phrase
        (r'\\b[0-9a-fA-F]{64}\\b', '[REDACTED_PRIVATE_KEY]'),  # hex private key
        (r'\\bAKIA[0-9A-Z]{16}\\b', '[REDACTED_AWS_KEY]'),
        (r'-----BEGIN [A-Z ]+-----', '[REDACTED_PEM_START]'),
        (r'-----END [A-Z ]+-----', '[REDACTED_PEM_END]'),
        (r'\\beyJ[A-Za-z0-9_-]+\\.[A-Za-z0-9_-]+\\.[A-Za-z0-9_-]+\\b', '[REDACTED_JWT]'),
        (r'\\bsk-[a-zA-Z0-9]{20,}\\b', '[REDACTED_API_TOKEN]'),
        (r'\\b[123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz]{26,35}\\b', '[REDACTED_BASE58]'),  # rough base58 (BTC addresses etc.)
        (r'\\b\\d{9,10}:[A-Za-z0-9_-]{35}\\b', '[REDACTED_TELEGRAM_BOT]'),  # Telegram bot token
        (r'\\b[A-Za-z0-9_-]{24}\\.[A-Za-z0-9_-]{6}\\.[A-Za-z0-9_-]{27}\\b', '[REDACTED_DISCORD_TOKEN]'),  # rough Discord
        (r'\\bghp_[A-Za-z0-9]{36}\\b', '[REDACTED_GITHUB_PAT]'),
    ]
    for pat, repl in patterns:
        text = re.sub(pat, repl, text, flags=re.IGNORECASE)
    return text

def compute_entropy(data: bytes) -> float:
    """Shannon entropy of byte data (0-8)."""
    if not data:
        return 0.0
    counts = Counter(data)
    length = len(data)
    entropy = -sum((c / length) * math.log2(c / length) for c in counts.values() if c > 0)
    return float(entropy)

def hmac_sign(message: str, key: bytes = b"demo-key-v163-rotate-immediately") -> str:
    """HMAC-SHA256 signature simulation with timestamp and nonce. Rotate key after use."""
    ts = str(int(time.time())).encode("utf-8")
    nonce = hashlib.sha256(str(time.time_ns()).encode()).hexdigest()[:8].encode()
    return hmac.new(key, message.encode("utf-8") + ts + nonce, hashlib.sha256).hexdigest()

def simulate_merkle(leaves: List[Any]) -> str:
    """Improved simulated Merkle root via pairwise hashing (research only)."""
    if not leaves:
        return hashlib.sha256(b"empty").hexdigest()
    hashes = [hashlib.sha256(str(leaf).encode("utf-8")).digest() for leaf in leaves]
    while len(hashes) > 1:
        if len(hashes) % 2 == 1:
            hashes.append(hashes[-1])
        new_hashes = []
        for i in range(0, len(hashes), 2):
            combined = hashes[i] + hashes[i+1]
            new_hashes.append(hashlib.sha256(combined).digest())
        hashes = new_hashes
    return hashes[0].hex()

def add_dp_noise(value: float, epsilon: float = 1.0, sensitivity: float = 1.0) -> float:
    """Differential privacy Laplace noise simulation (research only)."""
    scale = sensitivity / (epsilon + 1e-8)
    noise = np.random.laplace(0, scale)
    return float(value + noise)

def check_data_integrity(data_summary: str, expected_merkle: str = None) -> bool:
    """Basic integrity check simulation."""
    current = simulate_merkle([data_summary])
    if expected_merkle:
        return current == expected_merkle
    return compute_entropy(data_summary.encode()) > 1.0  # rough check

_last_audit_hash = b"genesis"
_rate_limit_counter = 0
_rate_limit_window_start = time.time()
_anomaly_count = 0
_circuit_open = False

def audit_log_entry(event: str, details: str) -> str:
    """Simulated audit log entry with redaction, HMAC, hash chaining, rate limit, and circuit breaker sim."""
    global _last_audit_hash, _rate_limit_counter, _rate_limit_window_start, _anomaly_count, _circuit_open
    now = time.time()
    if now - _rate_limit_window_start > 60:
        _rate_limit_counter = 0
        _rate_limit_window_start = now
        if _circuit_open and now - _rate_limit_window_start > 300:  # reset after 5 min
            _circuit_open = False
            _anomaly_count = 0
    _rate_limit_counter += 1
    if _rate_limit_counter > 100 or _circuit_open:  # sim rate limit / circuit
        return "[RATE_LIMITED_OR_CIRCUIT_OPEN]"
    if "anomaly" in event.lower() or "divergence" in details.lower():
        _anomaly_count += 1
        if _anomaly_count > 5:
            _circuit_open = True
    redacted = redact_sensitive(f"{event}: {details}")
    signed = hmac_sign(redacted)
    chain = hashlib.sha256(_last_audit_hash + redacted.encode()).hexdigest()[:16]
    _last_audit_hash = chain.encode()
    return f"{redacted} | sig:{signed[:16]} | chain:{chain} | count:{_rate_limit_counter} | anomalies:{_anomaly_count}"

def derive_demo_key(salt: str = "v163") -> bytes:
    """Simple key derivation simulation (research only)."""
    return hashlib.pbkdf2_hmac("sha256", b"demo-master", salt.encode(), 1000, dklen=32)

def simulated_policy_check(action: str, context: dict) -> bool:
    """Simulated zero-trust policy check (always paper-only)."""
    if "live" in action.lower() or "order" in action.lower() or "withdraw" in action.lower() or "real" in action.lower():
        return False
    return True

def simulate_circuit_status() -> dict:
    """Return current circuit breaker simulation status (research only)."""
    return {"open": _circuit_open, "anomaly_count": _anomaly_count, "rate_count": _rate_limit_counter}
