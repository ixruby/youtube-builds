"""
Trailing Stop Strategy Bot
===========================
Buys stocks and manages trailing stop losses.
When a stock rises, the stop follows it up.
When it drops by the trail %, it sells to lock in gains.

Uses Alpaca API for paper or live trading.
"""

import os
import time
import logging
from datetime import datetime, timedelta
from dotenv import load_dotenv
import alpaca_trade_api as tradeapi

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Stocks to trade
WATCHLIST = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]

# Trailing stop percentage (5% = sells if price drops 5% from peak)
TRAIL_PERCENT = 5.0

# How much cash to allocate per stock (dollars)
POSITION_SIZE = 2000

# Check interval in seconds (300 = 5 minutes)
CHECK_INTERVAL = 300

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("trailing-stop.log"),
    ],
)
logger = logging.getLogger(__name__)

api = tradeapi.REST(
    key_id=os.getenv("ALPACA_API_KEY"),
    secret_key=os.getenv("ALPACA_SECRET_KEY"),
    base_url=os.getenv("ALPACA_BASE_URL", "https://paper-api.alpaca.markets"),
    api_version="v2",
)

# Track highest prices for each position
high_water_marks: dict[str, float] = {}


def is_market_open() -> bool:
    """Check if the US stock market is currently open."""
    try:
        clock = api.get_clock()
        return clock.is_open
    except Exception as e:
        logger.error(f"Error checking market status: {e}")
        return False


def get_account_info() -> dict:
    """Get account balance and buying power."""
    account = api.get_account()
    return {
        "equity": float(account.equity),
        "cash": float(account.cash),
        "buying_power": float(account.buying_power),
    }


def get_current_positions() -> dict[str, dict]:
    """Get all current stock positions."""
    positions = {}
    for pos in api.list_positions():
        positions[pos.symbol] = {
            "qty": int(pos.qty),
            "avg_entry": float(pos.avg_entry_price),
            "current_price": float(pos.current_price),
            "market_value": float(pos.market_value),
            "unrealized_pl": float(pos.unrealized_pl),
            "unrealized_plpc": float(pos.unrealized_plpc),
        }
    return positions


def get_current_price(symbol: str) -> float | None:
    """Get the latest price for a symbol."""
    try:
        quote = api.get_latest_quote(symbol)
        price = quote.ap  # ask price
        if price is None or price == 0:
            price = quote.bp  # bid price fallback
        return float(price) if price else None
    except Exception as e:
        logger.error(f"Error getting price for {symbol}: {e}")
        return None


def buy_stock(symbol: str) -> bool:
    """Buy a stock using a market order, sized by POSITION_SIZE."""
    try:
        price = get_current_price(symbol)
        if price is None:
            logger.warning(f"Cannot get price for {symbol}, skipping buy")
            return False

        qty = int(POSITION_SIZE // price)
        if qty < 1:
            logger.warning(f"{symbol} price ${price:.2f} exceeds position size ${POSITION_SIZE}")
            return False

        account = get_account_info()
        if account["buying_power"] < qty * price:
            logger.warning(f"Insufficient buying power for {symbol}")
            return False

        order = api.submit_order(
            symbol=symbol,
            qty=qty,
            side="buy",
            type="market",
            time_in_force="day",
        )
        logger.info(f"BUY ORDER: {qty} shares of {symbol} @ ~${price:.2f} (order {order.id})")

        # Initialize high water mark at purchase price
        high_water_marks[symbol] = price
        return True

    except Exception as e:
        logger.error(f"Error buying {symbol}: {e}")
        return False


def sell_stock(symbol: str, qty: int, reason: str) -> bool:
    """Sell a stock position."""
    try:
        order = api.submit_order(
            symbol=symbol,
            qty=qty,
            side="sell",
            type="market",
            time_in_force="day",
        )
        logger.info(f"SELL ORDER ({reason}): {qty} shares of {symbol} (order {order.id})")

        # Clean up tracking
        high_water_marks.pop(symbol, None)
        return True

    except Exception as e:
        logger.error(f"Error selling {symbol}: {e}")
        return False


def check_trailing_stops():
    """
    Core logic: for each position, update the high water mark and check
    if the current price has dropped below the trailing stop level.
    """
    positions = get_current_positions()

    for symbol in WATCHLIST:
        if symbol not in positions:
            continue

        pos = positions[symbol]
        current_price = pos["current_price"]

        # Initialize high water mark if not tracked
        if symbol not in high_water_marks:
            high_water_marks[symbol] = current_price

        # Update high water mark if price is higher
        if current_price > high_water_marks[symbol]:
            old_hwm = high_water_marks[symbol]
            high_water_marks[symbol] = current_price
            logger.info(
                f"{symbol}: New high ${current_price:.2f} "
                f"(was ${old_hwm:.2f})"
            )

        # Calculate trailing stop level
        hwm = high_water_marks[symbol]
        stop_price = hwm * (1 - TRAIL_PERCENT / 100)

        logger.info(
            f"{symbol}: Price=${current_price:.2f} | "
            f"High=${hwm:.2f} | Stop=${stop_price:.2f} | "
            f"P&L={pos['unrealized_plpc']:.2%}"
        )

        # SELL if price drops below trailing stop
        if current_price <= stop_price:
            logger.warning(
                f"TRAILING STOP TRIGGERED for {symbol}! "
                f"Price ${current_price:.2f} <= Stop ${stop_price:.2f}"
            )
            sell_stock(
                symbol,
                pos["qty"],
                reason=f"trailing stop ({TRAIL_PERCENT}% from ${hwm:.2f})",
            )


def initial_buy():
    """Buy stocks from the watchlist that we don't already own."""
    positions = get_current_positions()

    for symbol in WATCHLIST:
        if symbol in positions:
            logger.info(f"Already holding {symbol}, skipping buy")
            continue

        logger.info(f"Buying {symbol}...")
        buy_stock(symbol)
        time.sleep(1)  # Brief pause between orders


def run():
    """Main loop: buy watchlist stocks, then monitor trailing stops."""
    logger.info("=" * 60)
    logger.info("TRAILING STOP STRATEGY BOT")
    logger.info(f"Watchlist: {WATCHLIST}")
    logger.info(f"Trail: {TRAIL_PERCENT}%")
    logger.info(f"Position size: ${POSITION_SIZE}")
    logger.info(f"Check interval: {CHECK_INTERVAL}s")
    logger.info("=" * 60)

    # Show account info
    account = get_account_info()
    logger.info(f"Account equity: ${account['equity']:,.2f}")
    logger.info(f"Buying power: ${account['buying_power']:,.2f}")

    # Initial purchase
    if is_market_open():
        initial_buy()
    else:
        logger.info("Market is closed. Will buy when market opens.")

    # Monitoring loop
    while True:
        try:
            if is_market_open():
                check_trailing_stops()
            else:
                logger.info("Market closed. Waiting...")

            time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:
            logger.info("Bot stopped by user.")
            break
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            time.sleep(60)


if __name__ == "__main__":
    run()
