#!/usr/bin/env python3
"""
TQQQ Buy/Sell Signal Generator

Strategy: 
- Buy TQQQ when QQQ is 5% or more above its 200-day SMA
- Sell TQQQ when QQQ is 3% or more below its 200-day SMA
- Otherwise, hold current position
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


class TQQQSignalGenerator:
    """Generates buy/sell signals for TQQQ based on QQQ 200 SMA strategy"""
    
    def __init__(self, buy_threshold=5.0, sell_threshold=-3.0, sma_period=200):
        """
        Initialize the signal generator
        
        Args:
            buy_threshold: Percentage above 200 SMA to generate buy signal (default: 5%)
            sell_threshold: Percentage below 200 SMA to generate sell signal (default: -3%)
            sma_period: Period for SMA calculation (default: 200 days)
        """
        self.buy_threshold = buy_threshold
        self.sell_threshold = sell_threshold
        self.sma_period = sma_period
        
    def fetch_qqq_data(self, start_date=None, end_date=None):
        """
        Fetch QQQ historical data
        
        Args:
            start_date: Start date for data (default: 30 years ago)
            end_date: End date for data (default: today)
            
        Returns:
            DataFrame with QQQ price data
        """
        if end_date is None:
            end_date = datetime.now()
        if start_date is None:
            start_date = end_date - timedelta(days=365*30)  # 30 years
            
        qqq = yf.Ticker("QQQ")
        data = qqq.history(start=start_date, end=end_date)
        
        if data.empty:
            raise ValueError("No data fetched for QQQ")
            
        return data
    
    def calculate_sma(self, data):
        """
        Calculate the Simple Moving Average
        
        Args:
            data: DataFrame with price data
            
        Returns:
            DataFrame with SMA added
        """
        df = data.copy()
        df['SMA_200'] = df['Close'].rolling(window=self.sma_period).mean()
        return df
    
    def calculate_percentage_from_sma(self, data):
        """
        Calculate percentage difference from SMA
        
        Args:
            data: DataFrame with price and SMA data
            
        Returns:
            DataFrame with percentage difference added
        """
        df = data.copy()
        df['Pct_from_SMA'] = ((df['Close'] - df['SMA_200']) / df['SMA_200']) * 100
        return df
    
    def generate_signals(self, data):
        """
        Generate buy/sell signals based on strategy
        
        Args:
            data: DataFrame with price, SMA, and percentage data
            
        Returns:
            DataFrame with signals added
        """
        df = data.copy()
        
        # Initialize signal column
        df['Signal'] = 'HOLD'
        
        # Generate signals based on thresholds
        df.loc[df['Pct_from_SMA'] >= self.buy_threshold, 'Signal'] = 'BUY'
        df.loc[df['Pct_from_SMA'] <= self.sell_threshold, 'Signal'] = 'SELL'
        
        return df
    
    def get_current_signal(self):
        """
        Get the current trading signal
        
        Returns:
            Dictionary with current signal information
        """
        # Fetch recent data (last year to ensure we have enough for SMA)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=400)
        
        data = self.fetch_qqq_data(start_date, end_date)
        data = self.calculate_sma(data)
        data = self.calculate_percentage_from_sma(data)
        data = self.generate_signals(data)
        
        # Get the most recent signal
        latest = data.iloc[-1]
        
        return {
            'date': latest.name.strftime('%Y-%m-%d'),
            'qqq_price': round(latest['Close'], 2),
            'sma_200': round(latest['SMA_200'], 2),
            'pct_from_sma': round(latest['Pct_from_SMA'], 2),
            'signal': latest['Signal']
        }
    
    def get_historical_signals(self, start_date=None, end_date=None):
        """
        Get historical signals for backtesting
        
        Args:
            start_date: Start date for analysis
            end_date: End date for analysis
            
        Returns:
            DataFrame with all signal data
        """
        data = self.fetch_qqq_data(start_date, end_date)
        data = self.calculate_sma(data)
        data = self.calculate_percentage_from_sma(data)
        data = self.generate_signals(data)
        
        return data


def main():
    """Main function to display current signal"""
    print("=" * 70)
    print("TQQQ Buy/Sell Signal Generator")
    print("=" * 70)
    print("\nStrategy:")
    print("- BUY when QQQ is >= 5% above 200-day SMA")
    print("- SELL when QQQ is <= -3% below 200-day SMA")
    print("- HOLD otherwise")
    print("=" * 70)
    
    # Initialize generator
    generator = TQQQSignalGenerator()
    
    # Get current signal
    print("\nFetching current signal...")
    try:
        signal_info = generator.get_current_signal()
        
        print("\n" + "=" * 70)
        print("CURRENT SIGNAL")
        print("=" * 70)
        print(f"Date:                {signal_info['date']}")
        print(f"QQQ Price:           ${signal_info['qqq_price']}")
        print(f"200-day SMA:         ${signal_info['sma_200']}")
        print(f"% from SMA:          {signal_info['pct_from_sma']:+.2f}%")
        print(f"\n>>> SIGNAL: {signal_info['signal']} <<<")
        print("=" * 70)
        
    except Exception as e:
        print(f"\nError generating signal: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
