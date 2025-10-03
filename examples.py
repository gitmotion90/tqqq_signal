#!/usr/bin/env python3
"""
Example usage of the TQQQ signal generator

This script demonstrates various ways to use the signal generator
"""

from tqqq_signal import TQQQSignalGenerator
from datetime import datetime, timedelta


def example_1_current_signal():
    """Example 1: Get current trading signal"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Get Current Trading Signal")
    print("="*70)
    
    generator = TQQQSignalGenerator()
    
    try:
        signal = generator.get_current_signal()
        
        print(f"\nDate: {signal['date']}")
        print(f"QQQ Price: ${signal['qqq_price']}")
        print(f"200-day SMA: ${signal['sma_200']}")
        print(f"Deviation from SMA: {signal['pct_from_sma']:+.2f}%")
        print(f"\nCurrent Signal: {signal['signal']}")
        
        # Interpretation
        if signal['signal'] == 'BUY':
            print("\n📈 Action: Consider buying TQQQ")
            print("   QQQ is significantly above its long-term average")
        elif signal['signal'] == 'SELL':
            print("\n📉 Action: Consider selling TQQQ")
            print("   QQQ is below its long-term average")
        else:
            print("\n⏸️  Action: Hold current position")
            print("   QQQ is near its long-term average")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Note: This example requires internet access to fetch market data")


def example_2_custom_thresholds():
    """Example 2: Use custom buy/sell thresholds"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Custom Thresholds")
    print("="*70)
    
    # More conservative thresholds
    generator = TQQQSignalGenerator(
        buy_threshold=3.0,    # Buy at 3% above SMA (more aggressive)
        sell_threshold=-2.0,  # Sell at 2% below SMA (tighter stop)
        sma_period=200
    )
    
    print("\nCustom Settings:")
    print(f"  Buy Threshold:  {generator.buy_threshold}%")
    print(f"  Sell Threshold: {generator.sell_threshold}%")
    print(f"  SMA Period:     {generator.sma_period} days")
    
    try:
        signal = generator.get_current_signal()
        print(f"\nSignal with custom thresholds: {signal['signal']}")
    except Exception as e:
        print(f"\n❌ Error: {e}")


def example_3_historical_analysis():
    """Example 3: Analyze historical signals"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Historical Signal Analysis")
    print("="*70)
    
    generator = TQQQSignalGenerator()
    
    # Analyze last year
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    print(f"\nAnalyzing period: {start_date.date()} to {end_date.date()}")
    
    try:
        data = generator.get_historical_signals(start_date, end_date)
        
        # Count signals
        buy_signals = (data['Signal'] == 'BUY').sum()
        sell_signals = (data['Signal'] == 'SELL').sum()
        hold_days = (data['Signal'] == 'HOLD').sum()
        
        print(f"\nSignal Distribution:")
        print(f"  BUY signals:  {buy_signals:4d} days ({buy_signals/len(data)*100:.1f}%)")
        print(f"  SELL signals: {sell_signals:4d} days ({sell_signals/len(data)*100:.1f}%)")
        print(f"  HOLD periods: {hold_days:4d} days ({hold_days/len(data)*100:.1f}%)")
        
        # Recent signals
        print("\nLast 10 trading days:")
        recent = data.tail(10)[['Close', 'SMA_200', 'Pct_from_SMA', 'Signal']]
        print(recent.to_string())
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Note: This example requires internet access to fetch market data")


def example_4_monitoring():
    """Example 4: Set up monitoring logic"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Signal Monitoring Logic")
    print("="*70)
    
    generator = TQQQSignalGenerator()
    
    print("\nThis example shows how to implement automated monitoring:")
    print("""
    # Pseudo-code for daily monitoring:
    
    def monitor_signal():
        generator = TQQQSignalGenerator()
        signal = generator.get_current_signal()
        
        if signal['signal'] == 'BUY':
            # Send notification (email, SMS, etc.)
            send_notification("🚨 BUY SIGNAL: Consider entering TQQQ position")
            
        elif signal['signal'] == 'SELL':
            # Send notification
            send_notification("⚠️ SELL SIGNAL: Consider exiting TQQQ position")
    
    # Run this daily at market close
    schedule.every().day.at("16:30").do(monitor_signal)
    """)
    
    print("\nFor actual implementation, you could use:")
    print("  • Python 'schedule' library for timing")
    print("  • Email SMTP for notifications")
    print("  • Twilio API for SMS alerts")
    print("  • Discord/Slack webhooks for messaging")


def main():
    """Run all examples"""
    print("="*70)
    print("TQQQ Signal Generator - Usage Examples")
    print("="*70)
    
    # Run examples
    example_1_current_signal()
    example_2_custom_thresholds()
    example_3_historical_analysis()
    example_4_monitoring()
    
    print("\n" + "="*70)
    print("Examples Complete!")
    print("="*70)
    print("\nNote: Examples requiring market data need internet connectivity.")
    print("In restricted environments, they will show error messages.")


if __name__ == "__main__":
    main()
