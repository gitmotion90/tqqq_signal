#!/usr/bin/env python3
"""
Backtest TQQQ signal strategy with different starting points

This script backtests the TQQQ buy/sell strategy over multiple time periods
and generates comprehensive results including performance metrics and visualizations.
"""

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import os
from tqqq_signal import TQQQSignalGenerator


class TQQQBacktester:
    """Backtest the TQQQ signal strategy"""
    
    def __init__(self, initial_capital=10000, buy_threshold=5.0, sell_threshold=-3.0):
        """
        Initialize the backtester
        
        Args:
            initial_capital: Starting capital for backtest
            buy_threshold: Buy threshold percentage
            sell_threshold: Sell threshold percentage
        """
        self.initial_capital = initial_capital
        self.signal_generator = TQQQSignalGenerator(buy_threshold, sell_threshold)
        
    def fetch_tqqq_data(self, start_date, end_date):
        """Fetch TQQQ historical data"""
        try:
            tqqq = yf.Ticker("TQQQ")
            data = tqqq.history(start=start_date, end=end_date)
            if data.empty:
                print(f"Warning: No TQQQ data available for {start_date} to {end_date}")
            return data
        except Exception as e:
            print(f"Error fetching TQQQ data: {e}")
            return pd.DataFrame()
    
    def backtest(self, start_date, end_date):
        """
        Run backtest for a specific period
        
        Args:
            start_date: Start date for backtest
            end_date: End date for backtest
            
        Returns:
            Dictionary with backtest results
        """
        try:
            # Get QQQ signals
            qqq_data = self.signal_generator.get_historical_signals(start_date, end_date)
            
            # Get TQQQ prices
            tqqq_data = self.fetch_tqqq_data(start_date, end_date)
            
            if tqqq_data.empty:
                return None
            
            # Merge data
            combined = pd.merge(
                qqq_data[['Signal', 'Pct_from_SMA']],
                tqqq_data[['Close']],
                left_index=True,
                right_index=True,
                how='inner'
            )
            combined.rename(columns={'Close': 'TQQQ_Close'}, inplace=True)
            
            # Simulate trading
            capital = self.initial_capital
            position = 0  # 0 = cash, 1 = invested
            shares = 0
            trades = []
            equity_curve = []
            
            for date, row in combined.iterrows():
                signal = row['Signal']
                tqqq_price = row['TQQQ_Close']
                
                # Execute trades based on signals
                if signal == 'BUY' and position == 0:
                    # Buy TQQQ
                    shares = capital / tqqq_price
                    position = 1
                    trades.append({
                        'date': date,
                        'action': 'BUY',
                        'price': tqqq_price,
                        'shares': shares,
                        'capital': capital
                    })
                elif signal == 'SELL' and position == 1:
                    # Sell TQQQ
                    capital = shares * tqqq_price
                    trades.append({
                        'date': date,
                        'action': 'SELL',
                        'price': tqqq_price,
                        'shares': shares,
                        'capital': capital
                    })
                    shares = 0
                    position = 0
                
                # Calculate current equity
                if position == 1:
                    current_equity = shares * tqqq_price
                else:
                    current_equity = capital
                
                equity_curve.append({
                    'date': date,
                    'equity': current_equity,
                    'tqqq_price': tqqq_price
                })
            
            # Calculate final equity
            if position == 1:
                final_equity = shares * combined.iloc[-1]['TQQQ_Close']
            else:
                final_equity = capital
            
            # Calculate metrics
            equity_df = pd.DataFrame(equity_curve)
            equity_df.set_index('date', inplace=True)
            
            total_return = ((final_equity - self.initial_capital) / self.initial_capital) * 100
            
            # Calculate buy and hold return
            buy_hold_shares = self.initial_capital / combined.iloc[0]['TQQQ_Close']
            buy_hold_final = buy_hold_shares * combined.iloc[-1]['TQQQ_Close']
            buy_hold_return = ((buy_hold_final - self.initial_capital) / self.initial_capital) * 100
            
            # Calculate maximum drawdown
            equity_df['cummax'] = equity_df['equity'].cummax()
            equity_df['drawdown'] = (equity_df['equity'] - equity_df['cummax']) / equity_df['cummax'] * 100
            max_drawdown = equity_df['drawdown'].min()
            
            return {
                'start_date': start_date,
                'end_date': end_date,
                'initial_capital': self.initial_capital,
                'final_equity': final_equity,
                'total_return': total_return,
                'buy_hold_return': buy_hold_return,
                'outperformance': total_return - buy_hold_return,
                'max_drawdown': max_drawdown,
                'num_trades': len(trades),
                'equity_curve': equity_df,
                'trades': trades
            }
            
        except Exception as e:
            print(f"Error during backtest: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def run_multiple_backtests(self, start_years):
        """
        Run backtests with different starting years
        
        Args:
            start_years: List of starting years to test
            
        Returns:
            List of backtest results
        """
        results = []
        end_date = datetime.now()
        
        for year in start_years:
            start_date = datetime(year, 1, 1)
            print(f"\nRunning backtest from {year}...")
            
            result = self.backtest(start_date, end_date)
            if result:
                results.append(result)
                print(f"  Total Return: {result['total_return']:.2f}%")
                print(f"  Buy & Hold Return: {result['buy_hold_return']:.2f}%")
                print(f"  Outperformance: {result['outperformance']:.2f}%")
                print(f"  Max Drawdown: {result['max_drawdown']:.2f}%")
                print(f"  Number of Trades: {result['num_trades']}")
        
        return results
    
    def save_results(self, results, output_dir='backtest_results'):
        """
        Save backtest results to files
        
        Args:
            results: List of backtest results
            output_dir: Directory to save results
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Save summary statistics
        summary_data = []
        for result in results:
            summary_data.append({
                'Start Year': result['start_date'].year,
                'End Date': result['end_date'].strftime('%Y-%m-%d'),
                'Initial Capital': f"${result['initial_capital']:,.2f}",
                'Final Equity': f"${result['final_equity']:,.2f}",
                'Total Return (%)': f"{result['total_return']:.2f}",
                'Buy & Hold Return (%)': f"{result['buy_hold_return']:.2f}",
                'Outperformance (%)': f"{result['outperformance']:.2f}",
                'Max Drawdown (%)': f"{result['max_drawdown']:.2f}",
                'Number of Trades': result['num_trades']
            })
        
        summary_df = pd.DataFrame(summary_data)
        summary_file = os.path.join(output_dir, 'backtest_summary.csv')
        summary_df.to_csv(summary_file, index=False)
        print(f"\nSummary saved to {summary_file}")
        
        # Save detailed results for each backtest
        for i, result in enumerate(results):
            year = result['start_date'].year
            
            # Save equity curve
            equity_file = os.path.join(output_dir, f'equity_curve_{year}.csv')
            result['equity_curve'].to_csv(equity_file)
            
            # Save trades
            if result['trades']:
                trades_df = pd.DataFrame(result['trades'])
                trades_file = os.path.join(output_dir, f'trades_{year}.csv')
                trades_df.to_csv(trades_file, index=False)
        
        print(f"Detailed results saved to {output_dir}/")
        
    def plot_results(self, results, output_dir='backtest_results'):
        """
        Create visualizations of backtest results
        
        Args:
            results: List of backtest results
            output_dir: Directory to save plots
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Plot 1: Equity curves for all backtests
        plt.figure(figsize=(14, 8))
        for result in results:
            year = result['start_date'].year
            equity_curve = result['equity_curve']
            plt.plot(equity_curve.index, equity_curve['equity'], 
                    label=f"From {year}", linewidth=2)
        
        plt.axhline(y=self.initial_capital, color='gray', linestyle='--', 
                   label='Initial Capital', linewidth=1)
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
        
        # Plot 2: Returns comparison
        start_years = [r['start_date'].year for r in results]
        strategy_returns = [r['total_return'] for r in results]
        buy_hold_returns = [r['buy_hold_return'] for r in results]
        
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
        
        # Plot 3: Maximum drawdown comparison
        max_drawdowns = [r['max_drawdown'] for r in results]
        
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
    """Main function to run backtests"""
    print("=" * 70)
    print("TQQQ Strategy Backtester")
    print("=" * 70)
    print("\nStrategy:")
    print("- BUY when QQQ is >= 5% above 200-day SMA")
    print("- SELL when QQQ is <= -3% below 200-day SMA")
    print("- HOLD otherwise")
    print("=" * 70)
    
    # Initialize backtester
    backtester = TQQQBacktester(initial_capital=10000)
    
    # Define starting years to test (last 30 years, but TQQQ started in 2010)
    # We'll test from 2010, 2012, 2015, 2018, 2020, 2022
    start_years = [2010, 2012, 2015, 2018, 2020, 2022]
    
    print(f"\nRunning backtests from starting years: {start_years}")
    print("=" * 70)
    
    # Run backtests
    results = backtester.run_multiple_backtests(start_years)
    
    if not results:
        print("\nNo backtest results generated.")
        return 1
    
    print("\n" + "=" * 70)
    print("Saving results and generating plots...")
    print("=" * 70)
    
    # Save results
    backtester.save_results(results)
    
    # Generate plots
    backtester.plot_results(results)
    
    print("\n" + "=" * 70)
    print("Backtest complete!")
    print("=" * 70)
    
    return 0


if __name__ == "__main__":
    exit(main())
