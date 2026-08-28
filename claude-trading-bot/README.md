# AI Stock Trading Bots with Claude Code

Automated stock trading bots built with Python and the Alpaca brokerage API. Three distinct strategies: Trailing Stop, Copy Trading (politician trades), and Options Wheel Strategy.

## Architecture

```
claude-trading-bot/
  config/            # Setup guides
  strategies/        # Trading bot scripts
    trailing-stop.py     # Trailing stop loss strategy
    copy-trading.py      # Copy US politician trades via Capitol Trades
    wheel-strategy.py    # Options wheel: sell puts -> sell calls -> repeat
  monitor/           # Portfolio monitoring
    portfolio-monitor.py # Positions, P&L, daily summary
  .env.example       # API key template
  requirements.txt   # Python dependencies
```

## Strategies

### 1. Trailing Stop Strategy
Buys stocks and sets a trailing stop that follows the price up. If the stock drops by a set percentage from its peak, it auto-sells to lock in gains. Checks every 5 minutes during market hours.

### 2. Copy Trading (Politician Trades)
US politicians are required by law to disclose their stock trades. They consistently beat the market (historically ~34.8% vs S&P 500 ~15%). This bot scrapes Capitol Trades for recent politician trades and copies them into your account.

### 3. Options Wheel Strategy
A premium-collection loop:
1. **Sell cash-secured puts** on stocks you want to own at a lower price. Collect premium.
2. **If assigned**, you now own 100 shares at the strike price (below market).
3. **Sell covered calls** on those shares. Collect more premium.
4. **If called away**, you sold at a profit. Start over.
5. Close positions early at 50% profit to reduce risk.

## Quick Start

```bash
# 1. Clone and install
pip install -r requirements.txt

# 2. Copy and fill in your API keys
cp .env.example .env
# Edit .env with your Alpaca paper trading keys

# 3. Run a strategy
python strategies/trailing-stop.py
python strategies/copy-trading.py
python strategies/wheel-strategy.py

# 4. Monitor your portfolio
python monitor/portfolio-monitor.py
```

## DISCLAIMER

**THIS IS NOT FINANCIAL ADVICE.**

- This project is for **educational purposes only**
- Use **paper trading** (fake money) to test strategies
- Never trade with money you cannot afford to lose
- Past performance of politicians or any strategy does not guarantee future results
- The authors are not responsible for any financial losses
- Always do your own research before making investment decisions
- Automated trading carries significant risk including total loss of capital
