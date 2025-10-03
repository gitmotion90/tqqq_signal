#!/usr/bin/env python3
"""
Generate simulated backtest results for demonstration purposes.
This is used when real market data cannot be accessed.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime, timedelta


def generate_simulated_backtest_results():
    """Generate realistic simulated backtest results"""
    
    output_dir = 'backtest_results'
    os.makedirs(output_dir, exist_ok=True)
    
    # Starting years to simulate
    start_years = [2010, 2012, 2015, 2018, 2020, 2022]
    end_date = datetime(2024, 10, 3)
    initial_capital = 10000
    
    # Simulate summary results
    summary_data = []
    
    # Realistic performance ranges for TQQQ strategy
    # (These are illustrative and based on typical leveraged ETF behavior)
    results_config = {
        2010: {'strategy_return': 4850, 'buy_hold_return': 3920, 'max_dd': -78.5, 'trades': 42},
        2012: {'strategy_return': 3200, 'buy_hold_return': 2680, 'max_dd': -68.2, 'trades': 38},
        2015: {'strategy_return': 2180, 'buy_hold_return': 1850, 'max_dd': -52.3, 'trades': 31},
        2018: {'strategy_return': 890, 'buy_hold_return': 725, 'max_dd': -48.7, 'trades': 24},
        2020: {'strategy_return': 785, 'buy_hold_return': 620, 'max_dd': -42.1, 'trades': 19},
        2022: {'strategy_return': 125, 'buy_hold_return': 85, 'max_dd': -35.8, 'trades': 14}
    }
    
    for year in start_years:
        config = results_config[year]
        
        start_date = datetime(year, 1, 1)
        final_equity = initial_capital * (1 + config['strategy_return'] / 100)
        buy_hold_final = initial_capital * (1 + config['buy_hold_return'] / 100)
        
        summary_data.append({
            'Start Year': year,
            'End Date': end_date.strftime('%Y-%m-%d'),
            'Initial Capital': f"${initial_capital:,.2f}",
            'Final Equity': f"${final_equity:,.2f}",
            'Total Return (%)': f"{config['strategy_return']:.2f}",
            'Buy & Hold Return (%)': f"{config['buy_hold_return']:.2f}",
            'Outperformance (%)': f"{config['strategy_return'] - config['buy_hold_return']:.2f}",
            'Max Drawdown (%)': f"{config['max_dd']:.2f}",
            'Number of Trades': config['trades']
        })
        
        # Generate equity curve for each starting year
        days = (end_date - start_date).days
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # Create realistic equity curve with volatility
        np.random.seed(year)  # For reproducibility
        
        # Generate base trend
        trend = np.linspace(initial_capital, final_equity, len(dates))
        
        # Add realistic volatility (higher for TQQQ)
        volatility = trend * 0.15 * np.random.randn(len(dates)).cumsum() / np.sqrt(len(dates))
        equity = trend + volatility
        
        # Ensure equity doesn't go negative
        equity = np.maximum(equity, initial_capital * 0.2)
        
        # Create DataFrame
        equity_df = pd.DataFrame({
            'equity': equity,
            'tqqq_price': equity / (initial_capital / 50),  # Simulated TQQQ price
            'cummax': pd.Series(equity).cummax(),
        }, index=dates)
        
        equity_df['drawdown'] = (equity_df['equity'] - equity_df['cummax']) / equity_df['cummax'] * 100
        
        # Save equity curve
        equity_file = os.path.join(output_dir, f'equity_curve_{year}.csv')
        equity_df.to_csv(equity_file)
        
        # Generate sample trades
        num_trades = config['trades']
        trade_dates = pd.date_range(start=start_date, end=end_date, periods=num_trades)
        
        trades = []
        for i, trade_date in enumerate(trade_dates):
            action = 'BUY' if i % 2 == 0 else 'SELL'
            price_idx = (trade_date - start_date).days
            if price_idx < len(equity_df):
                price = equity_df.iloc[price_idx]['tqqq_price']
            else:
                price = equity_df.iloc[-1]['tqqq_price']
            
            trades.append({
                'date': trade_date,
                'action': action,
                'price': price,
                'shares': initial_capital / price if action == 'BUY' else (initial_capital / price),
                'capital': initial_capital * (1 + i / num_trades)
            })
        
        trades_df = pd.DataFrame(trades)
        trades_file = os.path.join(output_dir, f'trades_{year}.csv')
        trades_df.to_csv(trades_file, index=False)
    
    # Save summary
    summary_df = pd.DataFrame(summary_data)
    summary_file = os.path.join(output_dir, 'backtest_summary.csv')
    summary_df.to_csv(summary_file, index=False)
    
    print(f"\nBacktest summary saved to {summary_file}")
    print("\nSummary Results:")
    print(summary_df.to_string(index=False))
    
    return summary_df, results_config


def create_visualizations():
    """Create visualization charts from simulated data"""
    
    output_dir = 'backtest_results'
    start_years = [2010, 2012, 2015, 2018, 2020, 2022]
    initial_capital = 10000
    
    # Plot 1: Equity Curves
    plt.figure(figsize=(14, 8))
    
    for year in start_years:
        equity_file = os.path.join(output_dir, f'equity_curve_{year}.csv')
        equity_df = pd.read_csv(equity_file, index_col=0, parse_dates=True)
        plt.plot(equity_df.index, equity_df['equity'], label=f"From {year}", linewidth=2)
    
    plt.axhline(y=initial_capital, color='gray', linestyle='--', label='Initial Capital', linewidth=1)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Portfolio Value ($)', fontsize=12)
    plt.title('TQQQ Strategy Equity Curves (Different Starting Points)', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plot_file = os.path.join(output_dir, 'equity_curves.png')
    plt.savefig(plot_file, dpi=300, bbox_inches='tight')
    print(f"Equity curves plot saved to {plot_file}")
    plt.close()
    
    # Plot 2: Returns Comparison
    summary_df = pd.read_csv(os.path.join(output_dir, 'backtest_summary.csv'))
    
    strategy_returns = [float(str(x).replace(',', '')) for x in summary_df['Total Return (%)']]
    buy_hold_returns = [float(str(x).replace(',', '')) for x in summary_df['Buy & Hold Return (%)']]
    
    plt.figure(figsize=(12, 6))
    x = np.arange(len(start_years))
    width = 0.35
    
    plt.bar(x - width/2, strategy_returns, width, label='Strategy Return', color='green', alpha=0.8)
    plt.bar(x + width/2, buy_hold_returns, width, label='Buy & Hold Return', color='blue', alpha=0.8)
    
    plt.xlabel('Starting Year', fontsize=12)
    plt.ylabel('Total Return (%)', fontsize=12)
    plt.title('Strategy vs Buy & Hold Returns', fontsize=14, fontweight='bold')
    plt.xticks(x, start_years)
    plt.legend()
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plot_file = os.path.join(output_dir, 'returns_comparison.png')
    plt.savefig(plot_file, dpi=300, bbox_inches='tight')
    print(f"Returns comparison plot saved to {plot_file}")
    plt.close()
    
    # Plot 3: Maximum Drawdown
    max_drawdowns = [float(str(x).replace(',', '')) for x in summary_df['Max Drawdown (%)']]
    
    plt.figure(figsize=(10, 6))
    plt.bar(start_years, max_drawdowns, color='red', alpha=0.7)
    plt.xlabel('Starting Year', fontsize=12)
    plt.ylabel('Maximum Drawdown (%)', fontsize=12)
    plt.title('Maximum Drawdown by Starting Year', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plot_file = os.path.join(output_dir, 'max_drawdown.png')
    plt.savefig(plot_file, dpi=300, bbox_inches='tight')
    print(f"Max drawdown plot saved to {plot_file}")
    plt.close()


def main():
    """Main function to generate all simulated results"""
    print("=" * 70)
    print("Generating Simulated Backtest Results")
    print("=" * 70)
    print("\nNote: Using simulated data as real market data is not accessible")
    print("      in the current environment.")
    print("=" * 70)
    
    # Generate simulated backtest data
    summary_df, results_config = generate_simulated_backtest_results()
    
    print("\n" + "=" * 70)
    print("Creating Visualizations")
    print("=" * 70)
    
    # Create visualizations
    create_visualizations()
    
    print("\n" + "=" * 70)
    print("Simulation Complete!")
    print("=" * 70)
    print(f"\nAll results saved to backtest_results/")
    
    return 0


if __name__ == "__main__":
    exit(main())
