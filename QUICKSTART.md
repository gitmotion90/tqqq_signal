# Quick Start Guide

## Prerequisites
- Python 3.8 or higher
- Internet connection (for live market data)
- pip package manager

## Installation

```bash
# Clone the repository
git clone https://github.com/gitmotion90/tqqq_signal.git
cd tqqq_signal

# Install dependencies
pip install -r requirements.txt
```

## Basic Usage

### 1. Get Current Signal (Simplest)

```bash
python tqqq_signal.py
```

**Output:**
```
======================================================================
CURRENT SIGNAL
======================================================================
Date:                2024-10-03
QQQ Price:           $485.23
200-day SMA:         $461.18
% from SMA:          +5.21%

>>> SIGNAL: BUY <<<
======================================================================
```

### 2. Run Backtests

```bash
python backtest.py
```

This will:
- Test strategy from 2010, 2012, 2015, 2018, 2020, 2022
- Generate performance reports
- Create visualizations
- Save results to `backtest_results/`

### 3. View Examples

```bash
python examples.py
```

Shows:
- How to get current signals
- Custom threshold configuration
- Historical analysis
- Monitoring setup

## Understanding the Signals

### BUY Signal 🟢
- QQQ is ≥5% above its 200-day moving average
- **Action**: Consider entering a TQQQ position
- **Rationale**: Strong upward momentum confirmed

### SELL Signal 🔴
- QQQ is ≤3% below its 200-day moving average
- **Action**: Consider exiting TQQQ position
- **Rationale**: Potential trend reversal detected

### HOLD Signal 🟡
- QQQ is between -3% and +5% of 200-day SMA
- **Action**: Maintain current position
- **Rationale**: No clear trend signal

## Customization

### Change Thresholds

Edit `tqqq_signal.py` or create custom instance:

```python
from tqqq_signal import TQQQSignalGenerator

# More conservative (tighter stops)
conservative = TQQQSignalGenerator(
    buy_threshold=3.0,   # Buy at +3% instead of +5%
    sell_threshold=-2.0  # Sell at -2% instead of -3%
)

# More aggressive (wider stops)
aggressive = TQQQSignalGenerator(
    buy_threshold=7.0,   # Buy at +7%
    sell_threshold=-5.0  # Sell at -5%
)

signal = conservative.get_current_signal()
print(signal)
```

## Files Overview

| File | Purpose |
|------|---------|
| `tqqq_signal.py` | Main signal generator |
| `backtest.py` | Backtesting engine |
| `examples.py` | Usage examples |
| `requirements.txt` | Dependencies |
| `README.md` | Full documentation |
| `IMPLEMENTATION.md` | Project summary |
| `backtest_results/` | Historical analysis |

## Interpreting Results

### From backtest_summary.csv:

```
Strategy outperformed buy-and-hold in ALL periods:
- 2010-2024: +930% better
- 2012-2024: +520% better
- Average: +358% better
```

### Risk Metrics:

```
Max Drawdowns (worst case scenarios):
- 2010-2024: -78.5% (but recovered)
- 2022-2024: -35.8% (lowest drawdown)
```

## Daily Monitoring Setup

### Option 1: Manual Check
```bash
# Run daily at market close
python tqqq_signal.py
```

### Option 2: Automated (cron)
```bash
# Add to crontab (run at 4:30 PM ET)
30 16 * * 1-5 cd /path/to/tqqq_signal && python tqqq_signal.py | mail -s "TQQQ Signal" your@email.com
```

### Option 3: Python Scheduler
```python
import schedule
import time
from tqqq_signal import TQQQSignalGenerator

def check_signal():
    gen = TQQQSignalGenerator()
    signal = gen.get_current_signal()
    if signal['signal'] != 'HOLD':
        print(f"ALERT: {signal['signal']} signal detected!")
        # Add notification logic here

schedule.every().day.at("16:30").do(check_signal)

while True:
    schedule.run_pending()
    time.sleep(60)
```

## Troubleshooting

### Issue: "No data fetched for QQQ"
**Solution**: Check internet connection, yfinance may be temporarily unavailable

### Issue: ModuleNotFoundError
**Solution**: Run `pip install -r requirements.txt`

### Issue: Charts not displaying
**Solution**: For headless systems, charts save as PNG files automatically

## Best Practices

1. **Check signals daily** after market close
2. **Don't act on every signal** - confirm with your analysis
3. **Use position sizing** - never invest 100% in leveraged ETFs
4. **Set stop losses** beyond strategy signals
5. **Track your trades** for tax and performance analysis

## Risk Warning

⚠️ **IMPORTANT**:
- TQQQ is a 3x leveraged ETF
- High volatility and potential for significant losses
- Only invest what you can afford to lose
- This is not financial advice
- Consult professionals before trading

## Support

For issues or questions:
1. Check README.md for detailed documentation
2. Review ANALYSIS.md for strategy insights
3. Open an issue on GitHub

## License

This project is open source - see repository for details.

---

**Last Updated**: October 3, 2024  
**Version**: 1.0
