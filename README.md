# AIxTech Crypto Trading System v163

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (incl. ADX proxy for trend strength, Keltner Channel position, OBV slope confirmation, volume-price divergence anomaly, enhanced adaptive weighting with regime/trend adjustment, expanded multi-horizon 5/10/20/50-period ROC, refined indicators from prior versions including CCI, Williams %R, MACD histogram, Bollinger, StochRSI, Ichimoku, TEMA, etc.), and strengthened zero-trust cyber and data security architecture with dedicated security module for expanded redaction (incl. wallets/txs/seeds/private keys/AWS/SSH/PEM/JWT/API tokens/base58/Telegram/Discord/GitHub PATs), entropy, HMAC rotation sim with timestamp and nonce, improved Merkle tree audits, differential privacy noise sim, multi-stat + kurtosis + skewness + correlation + z-score + autocorrelation + Jarque-Bera + vol-price anomaly detection, audit chaining, rate limit sim, circuit breaker sim, simulated policy checks, and AI-agent harness principles for safe development.

**Disclaimer:** Research and educational purposes only. No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Builds on previous versions (v11–v162) and the AI coding-agent harness from [zeekiankok92/aixtech-agent-harness-demo](https://github.com/zeekiankok92/aixtech-agent-harness-demo). Features:

- Asset-class specific strategies: Majors (BTC/ETH), Large Alts, DeFi tokens, Stablecoins, High-Volatility alts, Perpetual Futures, with refined thresholds, dynamic weights, and trend strength adjustment
- Advanced multi-factor signals with ADX, Keltner, OBV, CCI, Williams %R, volume confirmation, MACD hist, Bollinger position, StochRSI and Ichimoku proxies for better momentum, overbought/oversold, trend strength, and support/resistance confirmation, plus multi-period regime detection and TEMA cycle/trend tools
- Adaptive sizing based on volatility targeting, regime, trend strength (ADX), anomalies (z-score + kurtosis + skewness + indicator disagreement + autocorr + normality + volume + vol-price divergence), multi-horizon agreement, and asset class
- Adaptive risk gates with volatility-adjusted and trend-strength-adjusted thresholds and anomaly veto and multi-stat detection
- Zero-trust security enhancements including expanded redaction, entropy checks, simulated Merkle tree, HMAC rotation via dedicated module, DP noise, audit chaining, rate limiting simulation, circuit breaker, key derivation sim, policy checks
- Synthetic data mode by default

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
```

## Security
See SECURITY.md and src/crypto_trading/security.py. Paper-only; no live keys or execution.

## Licence
MIT
