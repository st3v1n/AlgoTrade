# ⚡ VORTEX // High-Frequency Volatility Scanner

> "Speed is the only edge that matters."

Vortex is a multi-threaded, latency-optimized arbitrage engine designed to detect volatility vectors across major CEX liquidity pools. It leverages `ccxt` for unified API access and `concurrent.futures` for non-blocking I/O operations.

## 🧱 Architecture

- **Core Engine**: Python 3.12+ (Async/Threaded)
- **Connectivity**: CCXT (17+ Exchanges Supported)
- **Heuristics**: Volatility-Weighted VWAP Analysis
- **Safety**: Real-time Wallet Status Checks (Deposit/Withdraw)
- **Visualization**: Streamlit "Dark Ops" Dashboard

## 🚀 Quick Start

### 1. Supply Chain
Ensure you have the required runtime environment.
```bash
pip install -r requirements.txt
```

### 2. Configuration
Create a `.env` file in the root directory.
```ini
TELEGRAM_TOKEN=your_bot_token
CHAT_ID=your_chat_id
```

### 3. Execution
**Headless Engine (Production)**
Runs the core scanning logic with atomic logging.
```bash
python scanner.py
```

**visualizer (Monitoring)**
Launches the local telemetry dashboard.
```bash
streamlit run app.py
```

## 🛠️ Optimization Notes

- **Parallel Init**: Exchange handshake time reduced by ~85% via `ThreadPoolExecutor` batching.
- **Atomic Logging**: Queue-based logging implementation prevents stream interleaving during high-throughput scanning.
- **Trap Detection**: Integrated wallet status verification prevents routing into disabled liquidity pools (common CEX trap).

## ⚠️ Disclaimer
This software is for educational and research purposes only. High-frequency trading involves significant financial risk. Use at your own peril.
