# TQQQ Buy/Sell Signal Generator

An automated trading signal generator for TQQQ (ProShares UltraPro QQQ) based on QQQ's 200-day Simple Moving Average (SMA) strategy with configurable thresholds.

## Strategy Overview

This system generates buy/sell signals for TQQQ using the following rules:

- **BUY Signal**: Generated when QQQ price is **≥5% above** its 200-day SMA
- **SELL Signal**: Generated when QQQ price is **≤3% below** its 200-day SMA
- **HOLD**: Maintain current position when neither threshold is met

### Why This Strategy?

The strategy leverages the momentum of the underlying index (QQQ) while using TQQQ's 3x leverage to amplify returns during bullish trends. The 200-day SMA serves as a long-term trend filter, helping to:

1. Enter positions during strong uptrends (5% above SMA)
2. Exit positions before significant downturns (3% below SMA)
3. Reduce whipsaws with asymmetric thresholds

## Features

- **Real-time Signal Generation**: Get current buy/sell signals based on latest QQQ data
- **Historical Backtesting**: Test strategy performance across multiple time periods
- **Comprehensive Metrics**: Track returns, drawdowns, and trade statistics
- **Visual Analytics**: Generate equity curves and performance comparisons
- **Flexible Configuration**: Adjust thresholds and parameters

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/gitmotion90/tqqq_signal.git
cd tqqq_signal
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Get Current Signal

Run the signal generator to see the current trading signal:

```bash
python tqqq_signal.py
```

Example output:
```
======================================================================
TQQQ Buy/Sell Signal Generator
======================================================================

Strategy:
- BUY when QQQ is >= 5% above 200-day SMA
- SELL when QQQ is <= -3% below 200-day SMA
- HOLD otherwise
======================================================================

Fetching current signal...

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

### Run Backtests

Execute backtests across multiple starting points:

```bash
python backtest.py
```

This will:
- Run backtests from multiple starting years (2010, 2012, 2015, 2018, 2020, 2022)
- Generate performance metrics and trade logs
- Create visualizations comparing strategy vs buy-and-hold
- Save all results to `backtest_results/` directory

## Backtest Results

The backtest module generates comprehensive results including:

### Summary Statistics
- Total return vs buy-and-hold comparison
- Maximum drawdown analysis
- Number of trades executed
- Outperformance metrics

### Generated Files
- `backtest_summary.csv`: Aggregate performance across all test periods
- `equity_curve_YYYY.csv`: Daily portfolio values for each starting year
- `trades_YYYY.csv`: Detailed trade log for each starting year
- `equity_curves.png`: Visual comparison of all equity curves
- `returns_comparison.png`: Strategy vs buy-and-hold bar chart
- `max_drawdown.png`: Drawdown analysis by starting year

### Sample Results

*(Results would be generated after running backtests with actual market data)*

## Code Structure

```
tqqq_signal/
├── tqqq_signal.py      # Main signal generator
├── backtest.py         # Backtesting engine
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── backtest_results/  # Generated backtest outputs (gitignored)
```

## Technical Details

### Signal Generator (`TQQQSignalGenerator`)

**Key Methods:**
- `fetch_qqq_data()`: Retrieves historical QQQ price data via yfinance
- `calculate_sma()`: Computes 200-day simple moving average
- `calculate_percentage_from_sma()`: Calculates deviation from SMA
- `generate_signals()`: Applies threshold logic to generate signals
- `get_current_signal()`: Returns the most recent trading signal

### Backtester (`TQQQBacktester`)

**Key Methods:**
- `backtest()`: Simulates strategy for a specific time period
- `run_multiple_backtests()`: Tests across multiple starting points
- `save_results()`: Exports metrics and data to CSV files
- `plot_results()`: Generates performance visualizations

### Strategy Parameters

Default configuration:
- **Buy Threshold**: 5.0% above 200-day SMA
- **Sell Threshold**: -3.0% below 200-day SMA
- **SMA Period**: 200 days
- **Initial Capital**: $10,000 (for backtests)

These can be customized by modifying the initialization parameters.

## Important Notes

### Risks and Disclaimers

⚠️ **THIS IS FOR EDUCATIONAL PURPOSES ONLY**

- This tool is provided for research and educational purposes
- Past performance does not guarantee future results
- TQQQ is a leveraged ETF with significant volatility and decay risks
- Consult a financial advisor before making investment decisions
- The authors are not responsible for any trading losses

### Limitations

- Data depends on yfinance API availability
- TQQQ started trading in February 2010, limiting historical backtests
- Does not account for:
  - Trading fees and commissions
  - Slippage
  - Tax implications
  - Leverage decay over extended periods

## Development

### Running Tests

Currently, the repository does not include automated tests. To validate:

1. Run signal generator: `python tqqq_signal.py`
2. Execute backtests: `python backtest.py`
3. Review generated outputs in `backtest_results/`

### Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Dependencies

- **yfinance**: Fetch market data from Yahoo Finance
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations
- **matplotlib**: Visualization and charting

See `requirements.txt` for specific versions.

## License

This project is open source and available for educational use.

## Contact

For questions or suggestions, please open an issue on GitHub.

---

**Happy Trading! 📈**

*Remember: Always do your own research and never invest more than you can afford to lose.*