"""AIxTech Crypto Trading System v163 - Paper-only research module."""
from .strategies import generate_signals
from .security import redact_sensitive, hmac_sign, simulate_merkle, audit_log_entry

__version__ = "163.0.0"
__all__ = ["generate_signals", "redact_sensitive", "hmac_sign", "simulate_merkle", "audit_log_entry"]
